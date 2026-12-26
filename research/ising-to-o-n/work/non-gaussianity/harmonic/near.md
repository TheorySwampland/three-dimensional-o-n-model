# 极点场的全距离二点估计

**研究推导，待复核。** 沿用[三轴染色](paint.md#结论)的全部设定和记号。固定有限 $N\ge4$，三维最近邻单位球面，零场偶周期磁化率端点的周期热力学极限，W 和可积二荷纪录。计算时按主磁窗 $f$ 取实场 $tM$，$t^2\tau$ 在固定正紧区间，先热力学后格距。

## 结论

取任意固定内支紧盒 $I\Subset D$。对每个 $\epsilon>0$，所有 $i,j\in RI$，置 $r=(1\vee|i-j|_\infty)\wedge R$，$d_r=(R/r)^\epsilon$。沿用[磁权和二荷权](local.md#大窗和局部尺度)，
$$
 B(r)=b(R/r)^\rho,\quad D(r)=\max_{l\le r}(l/r)^\rho\sqrt{g_l},
 \quad m_r=D(r)^2/g,\quad R/r\lesssim m_r\lesssim(R/r)^\rho .
$$
则有
$$
  \boxed{\begin{aligned}
      V_{ij}(t)&\lesssim_\epsilon d_r\,g m_r,&
      B_{i|j}(t)&\lesssim_\epsilon d_r\,\sqrt g B(r),\\
      l_{ij}(t)&\lesssim_\epsilon d_r\, B(r)^2/m_r,&
      K_{ij}(t)&\lesssim_\epsilon d_r\, B(r)^2 .
  \end{aligned}}                                                       \tag{1}
$$
允许 $i=j$。因此在 $\rho<\rho'<3/2$ 时，归一化的横向二点和三腿核各由 $C(R/r)^{\rho'}$ 控制，二荷二点及磁核乘双访各由 $C(R/r)^{2\rho'}$ 控制。常数可依赖 $\rho'$。

## 拉回点对的尺度

由[距离权 (8)](paint.md#距离权)，当 $r\ge R t^{-\delta_0}$ 时 (1) 的右边可去掉 $d_r$。在余下范围，只需证明各式用 $t^\xi$ 代替 $d_r$，其中 $\xi>0$ 可任意小。先固定 $0<\sigma<1$，考虑
$$
                        m_r\le t^{2-\sigma}.                         \tag{2}
$$
这里 $R/r\lesssim t^2$。本节说明对 $V(t)/g,\ B_{i|j}(t)/(\sqrt g\,b),\ l(t)/b^2$ 及下面的零场亏损，可以将点值在每个坐标换成局部有号平均，精度取任意 $t^{-A}$。取 $0<\eta<1/10$，若 $r\ge t^{2\eta}$，则选宽度 $H=\lfloor r t^{-\eta}\rfloor$，沿用[分离点的变换](paint.md#分离点的变换)。那里对 $r_*=R t^{-\beta}$ 设 $\beta\le1/10$，只是为保证 $H$ 及空带上的节点数足够。现在 $r\ge t^{2\eta}$、$R/r\lesssim t^2$ 仍使 $H$ 及 $r/(C\log t)^C$ 远大于任一固定对数幂。代入所引证明，解析幅度 $(R/r)^C$ 仍至多是固定的 $t$ 幂，故同样成立。若 $r<t^{2\eta}$，直接取原点权重一，不作插值。由此各式均只须估计包含 $i,j$ 的边长固定倍 $r$ 的盒 $J$ 上相应非负核的算术平均，乘以
$$
                           C_{A,\eta} t^{12\eta}(1+\log t)^{12}.       \tag{3}
$$
这是六个坐标的最大权乘以盒点数的平方。保留的误差 $O(t^{-A})$ 在以下读数中均可忽略，$r=1$ 或点重合时没有误差。

## 非负盒测试

以 $w_i=\mathbf1_J(i)/|J|$ 表算术平均。按[横向的非负测试](strong.md#一张有限图上的比较)及零场盒和，
$$
                  V_t(w,w)\lesssim V_0(w,w)\lesssim g m_r .
$$
后式逐档用 $D(l)^2\le(r/l)^{2\rho}D(r)^2$ 和 $2\rho<3$。由[局部二次势和小剂量](energy.md#用较小的实剂量补高矩)，对任意固定 $\kappa>0$，
$$
        \sum_{a,b'} w_a w_{b'}[l_{ab'}(t)+t^{-2}K_{ab'}(t)]
                             \lesssim_\kappa B(r)^2m_r^{-1+\kappa}.
$$
确实在 (2) 有 $t^2>m_r$，所引证明在最后保留两项即可。由[三腿联合 Gram 核](../duplicate/spectral.md#特征值的两段估计)，Cauchy 给
$$
          \sum_{a,b'} w_a w_{b'} B_{a|b'}(t)
                          \lesssim_\kappa \sqrt g B(r)m_r^{\kappa/2}.
$$
于是 (1) 前三项均可用 $t^\xi$ 代替 $d_r$，只须取 $\eta,\kappa$ 充分小。

为证末项，置 $a_i=V_0(i,f)$，
$$
        S_{ij}=a_i a_j-D_{ij}(0),\qquad
        D_{ij}(0)=\tfrac12\langle z_i z_j\bar z_f^2\rangle_0 .
$$
由[单窗控制 (1)](strong.md#一张有限图上的比较)，$S_{ij}\ge0$ 且
$$
                   S(w,w)\le51\tau V_0(w,w)\lesssim\tau g m_r .
$$
因 $S/g$ 只需零场固定数目的磁腿，仍可用 (3)。取 $12\eta<\sigma$，由 (2) 得 $S_{ij}/g=o(1)$ 一致成立。$a_i\asymp\sqrt g$ 及[同号交错](../duplicate/shift.md#用原场的磁根控制系数)给 $D_{ij}(t)\gtrsim g$。再用[平移优化 (1)](../duplicate/trace.md#平移量可随点对选取)和刚才的三项估计，即得 $K_{ij}(t)\lesssim_\xi t^\xi B(r)^2$，可将前三项的 $\xi$ 减半再用。

## 局部场和过渡段

当 $t^2\le m_r$ 时，[局部带场矩 (4)–(6)](local.md#大窗和局部尺度)给全部估计，不损失任何 $t$ 幂。具体地，$V,K$ 是纵向对应标记中不接场的非负项，$B$ 是同一张横向图中一根零方向 $A_f$ 与三枚平面腿配对的读数除以固定常数，故至多付 $D(r)B(r)m_r^{-1/2}$。

最后设 $t^{2-\sigma}<m_r<t^2$，取 $t_0=\sqrt{m_r}$。在[极点展开的交错](point.md#一份可在极点尺度展开的量)中，取 $d=1$，即标记在场所在平面内取一正一负。对两个单荷或两个双荷，读数是次数至多一或二的非负系数多项式乘在正实轴不增的根比。对一枚单荷和一枚双荷则先除以场强，再使用至多一次多项式，见[三腿式 (6)](paint.md#分离点的变换)。因此从 $t_0$ 到 $t$，上述三项的放大至多分别为 $t^\sigma,t^{2\sigma},t^\sigma$。在 $t_0$ 用[局部矩 (4)](local.md#大窗和局部尺度)分别付 $D(r)^2,B(r)^2,D(r) B(r)/t_0$。回到 $t$，三份读数各自包含非负项 $V_{ij}(t)$、$K_{ij}(t)+t^2 l_{ij}(t)$、$\sqrt2 B_{i|j}(t)$。这给 (1) 所需上界，先取 $2\sigma<\xi$，再选上节的参数即可。这里没有用极短距离处磁窗臂的任何逐点下界。
