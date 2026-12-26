# 分量数变化时的开迹与删圈

研究推导，待复核。任意有限图，对真实温度与磁化率的混合导数，给出连续分量数的演化式。非平凡项是两种删去时间的比较。两种测度选取同一点的时间有完全相同的正半轴边缘，因此只需计入多点余项。另有从一份较大分量数直接降到实轴或圆周的版本。

## 径向卷积

记 $B=J/2$，$J$ 是无场球面模型的对称非负边强表，对角先取零。把各自旋的平方半径改为 $r_i>0$。令 $\alpha=N/2$，按[主子式的变换](../inequality/erase.md#主子式的变换)取
$$
 U_\alpha(r)=Z_\alpha(r)\prod_i\frac{r_i^{\alpha-1}}{\Gamma(\alpha)},
 \qquad \mathcal L U_\alpha=\det(\operatorname{diag}z-B)^{-\alpha}=F_\alpha,
 \qquad R=(\operatorname{diag}z-B)^{-1}.
$$
这是任意实数 $\alpha>0$ 的定义。用有向闭游走展开 $-\log\det$ 并按 $z_i^{-a}\mapsto r_i^{a-1}/\Gamma(a)$ 取逆，系数非负。各阶移去乘积因子后，在 $\alpha$ 的正紧区间、$B,r$ 的有界集上一致绝对收敛，允许有限阶微分。确实按总步数 $l$ 展开，取所有 $z_i$ 同为足够大的常数时，阶系数至多是 $C^{l+1}$。逆变换再除以 $\prod_i(\alpha)_{d_i}$，$d_i$ 是各点的出发次数，和为 $l$。有限阶微分至多多出多项式代价。实分量数只指这份正展开。

令 $D_A$ 为 $B$ 沿实对称阵 $A$ 的方向导数，允许对角项，记
$$
 K_A=D_A\log U_\alpha,\qquad L_{AC}=D_A D_C\log U_\alpha,\qquad
 S_{AC}=U_\alpha^{-1}\mathcal L^{-1}
                   [ F_\alpha\operatorname{tr}(R A R C)] .
$$
省略自变量时取 $(\alpha,r)$。用下标 $i$ 代替矩阵 $e_i e_i^{\mathsf T}$，则 $K_i=r_i$ 且 $L_{iA}=0$。在实际整数 $N\ge2$ 下令
$$
 W_A=\sum_{i,j} A_{ij}\sqrt{r_i r_j}\ s_i\cdot s_j,\qquad
 T_A=\sum_{i,j} A_{ij}\sqrt{r_i r_j}\ (X_i X_j-Y_iY_j)
$$
其中 $s_i$ 是单位方向，$X,Y$ 两轴正交。于是
$$
          K_A=\langle W_A\rangle,\qquad
          L_{AC}=\operatorname{Cov}(W_A,W_C),\qquad
          S_{AC}=\langle T_A T_C\rangle .                           \tag{1}
$$
末式因高斯变换后每根轴的协方差为 $R/2$，两根轴的平方差消去迹的乘积。

## 连续变化

对 $v\ge0,\ v\ne0$ 取测度 $q$。在每条单坐标射线上先给 $dw/w$，位置 $v=w e_i$。另对每条有起点的正长度有向闭游走给测度
$$
         \frac{\prod_{xy\text{ 为步}} B_{xy}}l
                  \prod_{i:d_i>0}\frac{v_i^{d_i-1}\,dv_i}{\Gamma(d_i)},
                      \qquad v_i=0\quad(d_i=0).
$$
这就是 $-\log\det(\operatorname{diag}z-B)$ 的跳跃测度。在 $v<r$ 上写
$$
 Q(dv)=q(dv)\frac{U_\alpha(r-v)}{U_\alpha(r)},\qquad
 P_A(dv)=(D_A q)(dv)\frac{U_\alpha(r-v)}{U_\alpha(r)},\qquad
 \delta f=f(\alpha,r)-f(\alpha,r-v).
$$
$Q$ 可有无穷质量。$P_A$ 的总质量是 $K_A/\alpha$，因 $\mathcal L(D_A q)=\operatorname{tr}(RA)$。若 $A$ 逐项非负且 $K_A>0$，归一后的 $P_A$ 是[完整开迹](../inequality/erase.md#完整路与擦圈)在端点对按 $A_{uv}\sqrt{r_u r_v}G_{uv}$ 选取时的总停留时间律，$G$ 为单位方向点积二点。

令 $\nu_A=(\delta K_A)Q-P_A$，这是有限有符号测度。则
$$
 \boxed{\begin{aligned}
   (\partial_\alpha-1/\alpha)K_A&=-Q[\delta K_A],\\
   (\partial_\alpha-1/\alpha)L_{AC}
                      &=-Q[\delta L_{AC}]+\nu_A[\delta K_C],\\
            \nu_A\{v_i\in dw\}&=0\qquad(0<w<r_i).
 \end{aligned}}                                                     \tag{2}
$$
末式对每个 $i$ 成立，不表示 $\nu_A$ 的总质量为零。特别对第二行的 $\delta K_C$ 可先减去任何有界可测和 $\sum_i g_i(v_i)$，只需 $g_i(0)=0$。

证明第一行用 $U_{\alpha+\epsilon}=U_\epsilon*U_\alpha$，对 $B$ 的导数也可只作用在 $U_\alpha$ 上再乘 $(\alpha+\epsilon)/\alpha$，因为变换后的对数导数正比于分量数。相减后取 $\epsilon\downarrow0$ 即得。具体地，$U_\epsilon(dv)/\epsilon$ 对在零处消失的一阶光滑函数的积分极限是 $q$ 的积分，这里还乘 $U_\alpha(r-v)\mathbf1_{v<r}$。无闭游走的乘积项逐点用
$v^{\epsilon-1}/\Gamma(\epsilon)$ 在 $[0,r_i]$ 上趋于零点质量，除 $\epsilon$ 后由一次差分依次给出各单坐标射线。非空项只留一条游走，各未访点仍取零点质量。上端奇性可按每个坐标作 Beta 积分，卷积后的阶乘控制与上节相同。第二行只需再取一次 $D_A$，因为 $D_A Q=-\nu_A$。同理给出对称式 $\nu_A[\delta K_C]=\nu_C[\delta K_A]$。

### 单点边缘

令 $p_i$ 为归一开迹命中 $i$ 的概率。先取 $A$ 逐项非负，最后按线性延拓。正半轴上两项都是
$$
   \boxed{\quad
      [(\delta K_A)Q]\{v_i\in dw\}
         =P_A\{v_i\in dw\}
         =\frac{K_A p_i}{r_i}(1-w/r_i)^{\alpha-1}\,dw .
        \quad}                                                       \tag{3}
$$
第二个等号也就是[命中后的单点时间](../inequality/erase.md#给定访问后的单点时间)。给出同时证明。把 $i$ 删去后的逆阵记为 $R^*$，删点余集为 $H$，记
$$
  u=B_{ii}+B_{iH}R^* B_{Hi},\qquad
  F_\alpha=F_\alpha^*(z_i-u)^{-\alpha},\qquad
  \operatorname{tr}(RA)
       =\operatorname{tr}(R^* A_{HH})+\frac{D_A u}{z_i-u}.
$$
两项分别对应避开和访问 $i$。只给其余坐标取 Laplace 变换时，$q$ 在 $v_i=w>0$ 上为 $e^{wu}\,dw/w$，对 $A$ 求导得到 $e^{wu}(D_Au)\,dw$。因此 $Q$ 在此处的密度是 $(1-w/r_i)^{\alpha-1}/w$。计算 $K_A(\alpha,r-v)Q$ 时，避开项沿用这一密度，访问项再乘 $1-w/r_i$。这是将 $U_\alpha K_A$ 变换中的 $(z_i-u)^{-\alpha-1}$ 取逆所得。两项分别乘回 $K_A(1-p_i),K_Ap_i$。相减即给 (3)，$P_A$ 一侧由 $D_Au$ 得到同式。

作为应用，若 $K_A$ 在全部 $0\le r'\le r$ 上随半径不减，并且 $A$ 只取一个固定端点对，则
$$
        1-\mathbb E_A|\{i:v_i>0\}|
             \ \le\ \alpha\partial_\alpha\log K_A\ \le\ 0 .         \tag{4}
$$
确实 $(\delta K_A)Q$ 此时非负。取一个端点用 (3) 给质量下界，按各点正半轴求和给上界。故在 $N=2$ 和 $N=1$ 两个初值处可直接用 Ginibre 或 Griffiths 得到 (4)。这里没有把这两个初值的半径单调性外推到实数区间。

## 固定较小的分量数

给定 $0<t<\alpha$，按概率律
$$
            \pi(du)=\frac{U_t(u)U_{\alpha-t}(r-u)}{U_\alpha(r)}\,du,
                         \qquad 0<u<r
$$
取 $u$。$2t$ 与 $2\alpha$ 都是整数时，就是保留 $2t$ 根轴的平方长度。令 $k_A=K_A(t,u)/t$，则 $\pi k_A=K_A/\alpha$ 且
$$
  \boxed{\quad
    \frac{L_{AC}}{\alpha^2}
       =\pi\frac{L_{AC}(t,u)}{t^2}
        +\operatorname{Cov}_\pi(k_A,k_C)
        -(1/t-1/\alpha)S_{AC}.
        \quad}                                                       \tag{5}
$$
确实 $(L_{AC}+K_AK_C)U_\alpha/\alpha^2$ 的变换等于
$$
 F_\alpha\left[\operatorname{tr}(RA)\operatorname{tr}(RC)
                         +\alpha^{-1}\operatorname{tr}(RARC)\right].
$$
在 $t$ 处用同式，再乘 $F_{\alpha-t}$ 即得。

写 $S_0=(S_{ij})_{i,j\in V}$，$s_A=(S_{iA})_i$。有
$$
  S_{ij}=Q[v_i v_j],\qquad S_{iA}=P_A[v_i],\qquad
        S_{ii}=\frac{r_i^2}{\alpha(\alpha+1)},\qquad
        S_{iA}=\frac{r_i K_A p_i}{\alpha(\alpha+1)} .
$$
首两式用对 $q$ 再按对角方向微分，后两式用 (3)。单坐标射线给 $S_0$ 严格正定。单独给定 $u_i$ 后 $k_A$ 均值是仿射函数，
$$
    \pi(k_A\mid u_i)=\frac{K_A}{\alpha}
               +\frac{S_{iA}}{S_{ii}}\left(\frac{u_i}t-\frac{r_i}\alpha\right).
$$
这是将 (3) 证明中的 $F_\alpha$ 分为 $F_t F_{\alpha-t}$ 后，只在第一项配分中插入 $\operatorname{tr}(RA)$。$u_i/r_i$ 的先验是 $\mathrm{Beta}(t,\alpha-t)$，访问项相对密度多乘 $\alpha u_i/(t r_i)$。同样的公式也可取 $A=j$。

令 $c_A=S_0^{-1}s_A$，$k_A^\circ=k_A-c_A^{\mathsf T}u/t$。则 $k_A^\circ$ 与**每一个** $u_i$ 的任意有界函数不相关。由 (5) 在 $C=i$ 的情形，
$$
  \frac{L_{AC}}{\alpha^2}
       =\pi\frac{L_{AC}(t,u)}{t^2}
        +\operatorname{Cov}_\pi(k_A^\circ,k_C^\circ)
        -(1/t-1/\alpha)(S_{AC}-s_A^{\mathsf T}S_0^{-1}s_C).          \tag{6}
$$
这里正交投影一次就消去所有单坐标函数，没有假定它们互相独立。

## 三维周期盒的真实温度

取 $r=\mathbf1$，$V$ 现在表示体积，$A=\mathbf1\mathbf1^{\mathsf T}/V$，$C=B$ 为邻接阵乘 $\beta/2$。则 $K_A=\chi$，$L_{AC}=\beta\partial_\beta\chi$。用[开迹与闭迹两种律](depletion.md#两种按时间取根的律)的 $n_1,n_2=\chi_2$ 表示平均不同访问点数，$m_1,m_2$ 记相应的平均步数。此处 $m_1,m_2$ 都不表示磁化。
$$
 S_{AC}=\frac{\chi m_1}{\alpha},\qquad S_{iC}=\frac{m_2}{\alpha},
 \qquad S_{iA}=\frac{\chi n_1}{V\alpha(\alpha+1)},\qquad
   \sum_j S_{ij}=\frac{n_2}{\alpha(\alpha+1)} .
$$
前两式因在 $\operatorname{tr}(RA)$ 或 $R_{ii}$ 上沿 $B$ 求导给游走标记一步，后两式为上节单点式和平移对称。故 (6) 化为
$$
 \boxed{\quad
   \frac{\beta\partial_\beta\log\chi}{\alpha^2}
       =\frac1\chi\left[\pi\frac{L_{AC}(t,u)}{t^2}
                        +\operatorname{Cov}_\pi(k_A^\circ,k_C^\circ)\right]
          -\frac{1/t-1/\alpha}{\alpha}\,n_1
                   \left(\frac{m_1}{n_1}-\frac{m_2}{n_2}\right).
       \quad}                                                        \tag{7}
$$
在 $t=1/2$ 或 $1$ 时方括号首项非负，末项比较的是每个不同访问位置的平均步数。投影后的协方差未定号，即使原表有格条件也不能直接使用。因而这里还没有得到真实温度的单调性。
