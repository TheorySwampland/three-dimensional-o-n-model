# 端点增边的带符号矩阵比较与串接

## 比较式

取任意有限零场单位球面铁磁图，整数 $N\ge2$。写 $C_{ab}=s_a\cdot s_b$，$G_{ab}=\langle C_{ab}\rangle$。选两端 $p,q$，$r=G_{pq}>0$，选一组允许测试的点 $I$，含两端。以下矩阵都限制到 $I$，用 $E=(e_p,e_q)$ 表示两列坐标向量。定义
$$
   K_{ij}=G_{ip}G_{jq}+G_{iq}G_{jp}
                    -N\operatorname{Cov}(C_{ij},C_{pq}).
$$
考虑如下端点带余量的半正定不等式：
$$
 \boxed{\qquad
       K\succeq (N+1)r\,GE\big((N-1)I_2+E^{\mathsf T}GE\big)^{-1}
                                         E^{\mathsf T}G .
 \qquad}                                                             \tag{1}
$$
它蕴含对任意有符号 $u$、$S=\sum_{i\in I}u_i s_i$ 的增边比较
$$
       N\operatorname{Cov}(|S|^2,C_{pq})
                      \le 2\langle S\cdot s_p\rangle
                             \langle S\cdot s_q\rangle .              \tag{2}
$$
$pq$ 不必是实键。若 (2) 在所有图上对所有端点和任意非负 $u$ 都成立，便对 $p,q$ 按非负乘积权求和得到[两窗口锐上界](../amplification.md)。有符号版的另一个用途是对单点回归余量作单调比较，见 [XY 树图的删除](../../os/regression.md#删除界的精确形式)。

**本页证明**，只测两个端点时，任意两端铁磁图都满足 (1)。两个满足 (1) 的图若串接，允许测试的点集取并，仍满足 (1)。不要求两端图内部是树，也不要求下文引入的辅助矩阵本身正定。因此任意复杂的两端图串成链后，可在全部串接点和两个端点作带符号测试。每个测试点另可挂任意一张只共用该点的图，并将其所有内部点纳入测试。

若 $p,q$ 属不同正耦合连通分量，$K=0$，直接对各分量作独立旋转即得。以下只讨论 $r>0$。

## 球谐商的另一侧比较

记两端点积的归一化带状球谐均值为 $h_l$，$h_0=1,\ h_1=r$。令
$$
              t_l=h_{l+1}/h_l,\qquad a(t)=\frac{1-t}{1+t}.
$$
对所有 $l\ge0$ 有
$$
   \boxed{\quad
       a(t_l)\le a(t_{l+1})
       \le \frac{N+2l+1}{N+2l-1}a(t_l) .
   \quad}                                                            \tag{3}
$$
第一条是[两端图的球谐对数凹性](../../longitudinal-zero/terminal.md)；该文还给出两端权在 $x=(1+C_{pq})/2$ 上的非负幂展开。未加权时 $x$ 服从对称 Beta 分布，两参数同为 $(N-1)/2$。在单幂 $x^k$ 的权下，
$$
        h_l(k)=\frac{k^{\underline l}}{(k+N-1)_l}.
$$
分子为下降阶乘，分母为上升阶乘。可由[球谐的维数移动](../../longitudinal-zero/terminal.md#球谐的维数移动)对 $x^k$ 分部积分 $l$ 次、再用 Beta 积分得到，$k<l$ 时为零。

记 $D=N+2l$。对 $k\ge l$ 有 $t_l(k)=(k-l)/(k+N-1+l)$，且
$$
       h_{l+2}(k)/h_l(k)=f_D(t_l(k)),\qquad
                 f_D(t)=\frac{t(Dt-1)}{D-t}.
$$
因 $f_D''(t)=2D(D^2-1)/(D-t)^3>0$，对单幂混合以 $h_l(k)$ 重新加权后用 Jensen，得
$$
                  t_l t_{l+1}\ge f_D(t_l).
$$
连通时各阶 $h_l>0$。除去 $t_l$，再改写成 $a$ 的不等式，即为 (3) 第二条。这里单幂本身在相邻商有定义时恰取上端等号。

## 改写为带两个端点代价的比较

令
$$
        c=\frac{N+1}{N-1},\qquad d=c-1,\qquad
        T=c G-\frac{K}{(N-1)r}.
$$
式 (1) 等价于对任意实向量 $w$ 都有
$$
 w^{\mathsf T}T w\le c\inf_{\xi\in\mathbb R^2}
      \left[(w+E\xi)^{\mathsf T}G(w+E\xi)+\frac2d|\xi|^2\right],       \tag{4}
$$
直接对右端完成平方即得。$T$ 在两个端点的对角为一。

若只测 $p,q$，则 $G$ 在此二阶块的非对角元为 $r$，$T$ 的非对角元为 $s=h_2/h_1$。后一条由
$N\langle C_{pq}^2\rangle=1+(N-1)h_2$ 代入定义。两矩阵的公共本征轴是和与差，故 (4) 等价于
$$
           \frac1{1\pm s}\ge \frac1c
                     \left(\frac1{1\pm r}+\frac d2\right).
$$
两条合起来即 $a(r)/c\le a(s)\le c a(r)$，由 (3) 得证。

## 串接的乘积公式

第一张图两端 $p,o$，第二张图两端 $o,q$，只在 $o$ 相交，外端点取 $p,q$。分别用下标 $1,2$ 标示原矩阵。则串接图中的 $G,T$ 在两侧的主块各自等于原矩阵，且对 $i$ 在第一侧、$j$ 在第二侧，
$$
                 G_{ij}=(G_1)_{io}(G_2)_{oj},\qquad
                 T_{ij}=(T_1)_{io}(T_2)_{oj}.                        \tag{5}
$$
事实上钉 $s_o=e_X$，两侧独立。$G$ 的公式及 $r=r_1 r_2$ 直接成立。若两个测试点都在第一侧，第二侧先积分，$C_{pq}$ 在相关式中可换成 $r_2 C_{po}$，故 $K$ 在第一侧为 $r_2 K_1$。另一侧相同。

对互跨两侧的情形，在钉住点的律下写
$$
       x_1=\langle X_i\rangle,\quad A_1=\langle X_i X_p\rangle,\quad
       B_1=\langle Y_i Y_p\rangle,\qquad Y\perp X ,
$$
另一侧把 $i,p$ 换成 $j,q$。则
$$
 \begin{aligned}
 \langle C_{ij}C_{pq}\rangle&=A_1A_2+(N-1)B_1B_2,\\
 G_{ip}&=A_1+(N-1)B_1,\quad
 G_{iq}=x_1 r_2,\quad G_{jp}=x_2 r_1,\\
 (T_1)_{io}&=(A_1-B_1)/r_1,\quad
 (T_2)_{oj}=(A_2-B_2)/r_2.
 \end{aligned}
$$
按定义
$$
 (N-1)r T_{ij}
  = r G_{ij} + N\langle C_{ij} C_{pq}\rangle
                             -G_{ip}G_{jq}-G_{iq}G_{jp}.
$$
代入上式恰剩 $(N-1)(A_1-B_1)(A_2-B_2)$，得到 (5)。

## 不要求辅助矩阵正定的合并

把测试写成 $w=w_1+w_2+w_o e_o$，其中 $w_i$ 仅支在第 $i$ 侧且不含 $o$。令
$$
        L_i(z)=(w_i+z e_o)^{\mathsf T}T_i(w_i+z e_o).
$$
由 (5) 和 $(T_i)_{oo}=1$，有代数恒等式
$$
 w^{\mathsf T}T w
      =\sup_{\tau\in\mathbb R}
       \left\{2\tau w_o-\tau^2+
        \sum_{i=1}^2\inf_{z\in\mathbb R}
               [L_i(z)-2\tau z+\tau^2]\right\}.                     \tag{6}
$$
确实，令 $t_i=e_o^{\mathsf T}T_i w_i$，内层下确界是
$w_i^{\mathsf T}T_i w_i-t_i^2+2\tau t_i$。外层给出 $(w_o+t_1+t_2)^2$ 所需的交叉项。

给两个外端任意改变量 $\xi_1,\xi_2$，写
$w_i'=w_i+\xi_i e_{\mathrm{外端}\,i}$，$g_i=e_o^{\mathsf T}G_i w_i'$。应用原图的 (4)，外端改变量固定，共用端改变量可自由取 $\eta$。于是 (6) 第 $i$ 个内层下确界至多为
$$
 \begin{aligned}
 \inf_{z,\eta}\big[
  &c(w_i'+(z+\eta)e_o)^{\mathsf T}G_i(w_i'+(z+\eta)e_o)
       +2c(\xi_i^2+\eta^2)/d -2\tau z+\tau^2\big]\\
  &= c\left((w_i')^{\mathsf T}G_i w_i'-g_i^2+2\xi_i^2/d\right)
                          +2\tau g_i+\frac{d}{2c}\tau^2 .
 \end{aligned}
$$
在两侧相加，(6) 中 $\tau^2$ 的系数恰为 $-1/c$，取上确界补上 $c(w_o+g_1+g_2)^2$。由 (5) 对 $G$ 的公式，所得正是 (4) 右侧在给定 $\xi_1,\xi_2$ 的值。最后对它们取下确界，完成串接证明。

在任意测试点挂独立子图时，给定原图自旋后，悬挂图的线性组合的条件均值为挂点自旋的常数倍，条件平方模方差为常数。于是 (2) 两侧和 (1) 的端点余量都只需把新增的系数按条件均值合并到挂点。$r=0$ 的分离情形则直接成立。

上述证明将 [XY 的树图回归](../../os/regression.md#一个严格成立的情形)推广至全部 $N\ge2$ 和任意两端替代，且保留串接所需的端点余量。未证明在每张两端替代图内部可同时允许任意测试点。

## 内部测试的等价单变量问题

设 $z=(1+C_{pq})/2$，$\mu=\langle z\rangle$，$\gamma=(N-1)/2$。给定两端自旋，记
$$
       P=\tfrac12(s_p+s_q),\quad Q=\tfrac12(s_p-s_q),\qquad
       \mathbb E[S\mid s_p,s_q]=f(z)P+g(z)Q .
$$
由于 $P,Q$ 正交且平方模分别为 $z,1-z$，记条件平方模方差为 $\sigma(z)$，便有
$$
              \mathbb E[|S|^2\mid s_p,s_q]
                 =z f(z)^2+(1-z)g(z)^2+\sigma(z).
$$
在 $E^{\mathsf T}GE$ 的和、差方向分别计算 (1)，可得等价条件
$$
 \begin{aligned}
 \mathbb E\big[(z-\mu)\big(z f^2+(1-z)g^2+\sigma\big)\big]
 &\le \frac{1-\mu}{\gamma+\mu}\big(\mathbb E[z f]\big)^2
    -\frac{\mu}{\gamma+1-\mu}\big(\mathbb E[(1-z)g]\big)^2 .         \tag{7}
 \end{aligned}
$$
左右两端对 $f,g$ 均可独立添加任意实常数，这对应改变测试的端点系数。只检验去掉端点系数的一种选取，不足以应用 (6)。两端权满足[非负展开及其系数对数凹性](../../longitudinal-zero/terminal.md)，但一般 $f,g,\sigma$ 的共同约束还有待研究。
