# 真面上同总荷预测差的负型二次式

**研究推导，待复核。** 在[真面移荷](../onset/translate.md)中固定全部可见面坐标，比较同一个一荷表分别扣去不同格点的单位荷后所得的可见磁预测。可用一份带两枚位置指标的矩阵控制所有差，也允许其中一次扣荷改为在开半图插入一枚平面源。以下有限图不等式不用 W。

## 记号与结论

用[真镜面的半图和 Fourier 系数](rotation.md#半图与端核)。固定一个开半图内的非负磁窗 $h$，记 $z_h=\sum_i h_i(s_i^1+\mathrm i s_i^2)$。允许用每处不同的可见方向，令 $F=\sum_i u_i\cdot V_i$，要求 $|u_i|\le h_i$。以下用单位球面坐标，不乘 $\sqrt2$。$\psi_{A;q}$ 表插入 $A$ 的第 $q$ 个 Fourier 系数，未插入时记 $\psi_q$。固定面上可见坐标 $v$ 且各 $r_i>0$，半图连通。对任意总荷为一的整数表 $k$，置
$$
 \begin{gathered}
     q_i=k-\delta_i,\qquad p_i=\psi_{q_i},\qquad
             d_i=\psi_{F;q_i},\qquad m_i=d_i/p_i,\\
     C=\psi_{z_h;k},\qquad
               D_{ij}=\psi_{\bar z_h;k-\delta_i-\delta_j}.
 \end{gathered}
$$
也可另取任意有限批开侧非负非零磁窗，每个窗 $g$ 作为一个新指标，定义
$$
 \begin{aligned}
         p_g&=\psi_{z_g;k},\qquad
         d_g=\psi_{F z_g;k},\qquad m_g=d_g/p_g,\\
         D_{ig}&=\psi_{\bar z_h z_g;q_i},\qquad
         D_{gw}=\psi_{\bar z_h z_g z_w;k}.
 \end{aligned}
$$
允许 $w=g$。于是 $p_i,p_g>0$，$C,D$ 逐项非负。对这组位置及磁窗的任意实列 $a$ 有
$$
 \boxed{\qquad
        p^\top a=0\quad\Longrightarrow\quad
           (d^\top a)^2\le -\,\tfrac C2\, a^\top D a .
       \qquad}                                                       \tag{1}
$$
特别取 $a=e_i/p_i-e_j/p_j$，其中任一指标都可以是新增磁窗，得
$$
 \boxed{\qquad
   p_i p_j (m_i-m_j)^2\le
      C\left[D_{ij}-\tfrac12\left(
                     D_{ii}\frac{p_j}{p_i}+D_{jj}\frac{p_i}{p_j}
                                 \right)\right]
                       \le C(D_{ij}-\sqrt{D_{ii}D_{jj}}).
       \qquad}                                                       \tag{2}
$$

## 保留紧邻三层系数

利用对平面作共轭的对称性，先把指标都变号。因此改取总荷为负一的 $\ell=-k$，
$$
   p_i=\psi_{\ell+\delta_i},\qquad d_i=\psi_{F;\ell+\delta_i},
       \quad C=\psi_{\bar z_h;\ell},\qquad
       D_{ij}=\psi_{z_h;\ell+\delta_i+\delta_j}.
$$
在面上以 $r_i t_i,r_i/t_i$ 代替 $z_i,\bar z_i$。给开侧另加源
$$
          \sum_g t_g\bar z_g+
                    s\left(F+\tfrac12\bar z_h-\tfrac12 z_h\right).
$$
有联合于 $t_i,t_g,s$ 的实稳定 Laurent 逼近，所谓稳定是乘去面变量 $t_i$ 的单项式分母后实稳定。

确实在[实锥逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中，将面上 $t_i$ 改为 $-\mathrm i t_i$，$1/t_i$ 改为 $\mathrm i/t_i$。磁窗变量 $t_g$ 也乘 $-\mathrm i$，$s$ 的方向先取
$$
               F-\tfrac{\mathrm i}2(\bar z_h+z_h).
$$
当 $\operatorname{Im}s>0$ 时该方向在闭锥中，因为 $|u_i|\le h_i$。面变量到开侧给的两种荷系数实部也都非负，由开上半平面得到。可先把可见方向稍微缩小，在没有源的内部点给两类荷各添一份趋零的正强度，再取极限。面内指数如[指定边计数](count.md#把计数保留在稳定式中)用非负线性因子清去分母。各逼近保留两类荷次数相等。若 $s$ 的 $z$ 腿和 $\bar z$ 腿分别有 $b,c$ 枚，面上总次数加上所有 $t_g$ 的次数为 $b-c$，故相位合计
$$
                   (-\mathrm i)^{b-c}(-\mathrm i)^{b+c}=(-1)^b .
$$
这正产生上述实系数的 Laurent 逼近。

乘面变量单项式 $\prod_i t_i^{M_i}$ 清去分母，其中各 $M_i$ 可再任意增大。对每个面变量取 $b_i=M_i+\ell_i$ 阶微分，除以 $b_i!$，再置 $t_i=x_i/(b_i+1)$。对额外的窗变量只置 $t_g=x_g$，不微分。所得多项式 $P(x,s)$ 实稳定。对面变量原次数 $\ell_i+j$ 的项，此步权为
$$
       \binom{b_i+j}{j}(b_i+1)^{-j}\longrightarrow 1/j!
              \quad(j\ge0),
$$
低于 $\ell_i$ 的项都消失。先将各 $M_i$ 送至无穷，再移去稳定逼近。在 $s=0$，按总次数条件只剩一次项。对 $s$ 的导数只剩零至二次。原始磁窗变量的二次系数已含指数展开的 $1/2!$，故包括全部对角，有
$$
       P(x,0)\longrightarrow p^\top x,\qquad
       \partial_s P(x,0)\longrightarrow
                   \tfrac12 C+d^\top x-\tfrac14 x^\top D x .
$$
这里只需有限批系数，原始 Laurent 级数的系数收敛可在各面变量的单位圆上读取。$x$ 导数也同时收敛。

对实 $x$ 用 $x_i,s$ 两处的 Rayleigh 不等式，
$$
          (\partial_{x_i} P)(\partial_s P)-P\,\partial_{x_i}\partial_s P
                                                          \ge0 .
$$
沿 $x=t a$，$p^\top a=0$，取极限并除以正的 $p_i$ 即得
$$
                   \tfrac12 C+t\,d^\top a
                                       -\tfrac14 t^2 a^\top D a\ge0
                                                   \qquad(t\in\mathbb R).
$$
这证明 (1)，也证明 $D$ 在 $p^\perp$ 上半负定。

## 单点处的配对与真首达

若 $i,j$ 都为面位置，(2) 乘 $r_i r_j$ 后对 $v,k$ 积分，由 Parseval 得
$$
   \int r_i r_j p_i p_j |m_i-m_j|^2\,d\lambda
          \le \langle z_i z_j\bar z_h\bar z_{\theta h}\rangle .
                                                                    \tag{3}
$$
复共轭不改右边。左边的测度正是[真面两次移位](../onset/translate.md#逐位置改变整数荷)的无源分子。右边不需将 $i,j$ 换成面平均。

再取 $h=g$，此时 $C=p_g$。用 (2) 对位置 $i$ 和磁窗 $g$ 得
$$
      (m_i-m_g)^2
       \le \frac{\psi_{|z_g|^2;q_i}}{p_i}
          -\frac{\psi_{|z_g|^2 z_g;k}}{2p_g}
          -\frac{p_g\psi_{\bar z_g;k-2\delta_i}}{2p_i^2}.
                                                                    \tag{4}
$$
在真面取一枚开左侧起窗 $f$。写
$Y_i(k)=r_i U_{i;q_i}$，其中 $U_i$ 是 $f$ 的[裸首达分子](rotation.md#半图与端核)，于是 $\sum_i Y_i=\psi_{z_f;k}$。将 (4) 乘 $Y_i p_g$ 后求和并积分，
$$
 \boxed{\begin{aligned}
    &\sum_i\int Y_i p_g (m_i-m_g)^2\,d\lambda
       +\tfrac12\sum_i\int Y_i
                  \frac{p_g^2\psi_{\bar z_g;k-2\delta_i}}{p_i^2}\,d\lambda\\
    &\qquad\le
       \sum_i\int Y_i p_g
                    \frac{\psi_{|z_g|^2;q_i}}{\psi_{q_i}}\,d\lambda
                -\tfrac12\langle z_f\bar z_{\theta g}
                                            |z_{\theta g}|^2\rangle .
 \end{aligned}}                                                      \tag{5}
$$
例如在[首穿的定标假设](particle.md#记号)及 W 下，用固定的定标体窗，最末项的二分之一四点趋于 $B(f,g)G(g,g)$。所以若能将第一项的真首达加权比值从上控制到这个数，就得到所需的无归一化均方移位比较。这里的分母只插了面荷，**没有**扣首达前缀。还不能把这个比值直接换成扣量后的磁矩。
