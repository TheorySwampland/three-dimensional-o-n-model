# 中面真实横向簇的柱曲率判据

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设有[非零全格距磁场极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。写 $g_R=a_R^2$ 为全格零场复二点的轴值，$1/2<\Delta<3/4$ 见[严格端点](../../../ising-to-o-n/work/xy-cft/endpoint/strict.md)。取[标准柱](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，内部为 $[-R,R]\times[-4R,4R]^2$，自由侧壁，$u,v$ 是两固定端面在内层产生的场。置 $T_R=K_h(u,v)$，$h=u+v$。在原场下用[真实横向 FK 取样](colour.md#结论)，按 $U_A V_A/T_R$ 得簇 $A$。中面读数取
$$
      S_R=\{0\}\times[-R,R]^2,\qquad
      Z_R=\frac1{|S_R|a_R}\sum_{i\in A\cap S_R}|Y_i|.
$$
不需要把横向簇再与场端额外接线。

## 判据

有 $\delta_0>0$ 和固定整数 $d\ge1$ 满足下列两项。

* 每一尺度 $T_R\ge1$ 和每个固定 $j\ge1$ 有
$$
       \boxed{\qquad \mathbb E_{uv} Z_R^j
                          \le C_j T_R^{-\delta_0} .\qquad}           \tag{1}
$$
* 对任意 $K<\infty$ 有 $\epsilon_K>0$，若
$T_R+T_{\lfloor 2^{-d} R\rfloor}\le K$，则充分大的 $R$ 上
$$
             \Pr_{uv}\{Z_R\ge\epsilon_K\}\ge\epsilon_K .             \tag{2}
$$

故全尺度柱曲率一致有界等价于 $\inf_R \mathbb E_{uv}(1\wedge Z_R)>0$。还有[周期压强尾部下密度](../current/density.md#相同的尾部下密度)的同值判据。写 $T_i^*=T_{2^i}$，$P_i^*=[\mathbb E_{uv}(1\wedge Z_{2^i})]^{-1}$，则
$$
     \boxed{\quad
       d(P^*)=d(T^*),\qquad
       d(X)=\inf_{L<\infty}\liminf_{n\to\infty}
                        \frac1n\#\{2\le i\le n:X_i>L\}.
        \quad}                                                      \tag{3}
$$
式 (1) 不读取任何其它柱。式 (2) 的较早一步只在同号荷估计使用，(3) 保留同一个尾部密度。这里没有证明中面磁质量下界无条件成立。

## 同一根柱上改进中面一臂

令 $f$ 为 $S_R$ 的均匀概率。更一般地，对中面上任一非负表，令 $F(c)$ 为相对角余弦 $c$ 时的配分，$H(c)=F(c)/F(1)$。将右端转至正交方向，左端留在 $X$ 正向，记此时平均为 $\langle\cdot\rangle_\perp$。有
$$
 \langle Y_f\rangle_\perp\ge K_h(f,v)=m_f/2,\qquad
 \langle e^{t Y_f}\rangle_\perp
           \le H(0)^{-1}\langle e^{2tY_f}\rangle_h^{1/2}\qquad(t\ge0).
                                                                    \tag{4}
$$
首项按实色展开，$Y_f$ 只能接到右端 $v$，每条这样的路相对于原横向路多出的因子为余图角比 $H_p(0)/H(0)\ge1$，见[角度 Rayleigh 比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。反射交换两端给等号。第二项用真实中面角记录。若 $\rho_0,\rho_1$ 是两端同时对齐于第一轴、同时对齐于第二轴的中面概率密度，则正交时的中面密度为
$H(0)^{-1}\sqrt{\rho_0\rho_1}$。这是相反两半的条件独立和反射，把面内作用各分一半即可。用 Cauchy 得 (4)。

在 $\langle e^{2tY_f}\rangle_h$ 中，每个偶次展开仅有横向腿直接互配，逐路撤去原纵场只会增大。对 $S_R$ 的均匀概率，按[平面次二次增压 (2)](../../../ising-to-o-n/work/xy-cft/arm/power.md#结果)和[端角代价 (1)](../../../ising-to-o-n/work/lee/phase/angle.md#定理)，
$$
      \frac{t m_f}{2a_R}\le
      \log\langle e^{tY_f/a_R}\rangle_\perp
                  \le C T_R+C t^{2-\omega}.
$$
取 $t=(1+T_R)^{1/(2-\omega)}$，得
$$
          m_f\le C a_R(1+T_R)^\theta,\qquad
          \theta=(1-\omega)/(2-\omega)<1/2 .                        \tag{5}
$$
用平面距离求和有 $G(f,f)\lesssim a_R^2$，$G$ 指本柱撤场单分量二点，增边到全格即可。于是[换色指数尾的系数](contact.md#单个窗口)给 (1)，可取 $\delta_0=1/2-\theta$。这一步去掉了必须取曲率纪录或要求早期曲率与当前同阶的限制。

## 一个有限图下界

取任意非负 $f$。在任意两组标签的有限图上有
$$
 \boxed{\quad
     \mathbb E\sum_C U_C V_C F_C^2
           \ge K_h(u,f)K_h(v,f)-\tfrac12 M(f,f),\quad
           M_{ij}=\langle X_iX_j-Y_iY_j\rangle_h .
 \quad}                                                             \tag{6}
$$
先按[横向符号正关联](../../../ising-to-o-n/work/xy-cft/amplitude/ward.md#一个逐窗估计)，非负权横向两单项式的协方差非负，$X_h$ 与 $Y_f^2$ 的协方差非正。对 $Y_hY_f^2$ 用整体旋转分部积分，再对 $X_fY_f$ 用同一公式，
$$
 \begin{aligned}
  2\operatorname{Cov}(Y_uY_v,Y_f^2)
   &\le\operatorname{Cov}(Y_h^2,Y_f^2)\\
   &=\operatorname{Cov}(X_h,Y_f^2)+2\langle Y_h X_fY_f\rangle_h
      \le 2M(f,f).
 \end{aligned}
$$
在 FK 图写 $D_u=\sum_C U_C F_C$，$D_v$ 同样定义。取独立簇号，
$$
  \operatorname{Cov}(Y_uY_v,Y_f^2)
    =\operatorname{Cov}(S_{uv},S_{ff})
              +2\mathbb E[D_uD_v-\sum_C U_C V_C F_C^2].
$$
两个 $S$ 及两个 $D$ 各自正关联，且 $\mathbb E D_u=K_h(u,f)$，即得 (6)。这里保留 $M(f,f)$，在小窗上可严格小于磁化平方。

## 正的中面质量

设 $R$ 足够大，$x\in S_R$。平移一座 $Q_R$ 使其中心位于 $x$，恰能将两时间面与现有两组场端对齐。只在这座小盒内保留普通边，钉两面得到的中心磁化至少为六面全钉时的三分之一。这由立方对称性和[非负场次可加性](../../../ising-to-o-n/work/lee/response.md#正场与分离源)得到，每条缺边的场按面分别计算。恢复标准柱并用[正边界下界](../../../ising-to-o-n/work/xy-cft/amplitude/natural.md)，故
$$
                           m_x\ge W_R/3\ge c_0 a_R.                 \tag{7}
$$

在 (2) 的较早一步有界时，由[一臂上界 (1)](../../../ising-to-o-n/work/xy-cft/charge/soft.md#一臂与软场)，可使 $w=W_{\lfloor R/4\rfloor}\le C_K a_R$。例如固定 $d=6$，用 $5\lfloor R/64\rfloor\le\lfloor R/4\rfloor$ 及 $W$ 单调。令 $s$ 为 $R$ 的一个充分小的固定比例，允许依赖 $K$，使 $w\le\epsilon_0 a_s$。取原点附近中面方块上的均匀概率 $f'$，边长 $l$ 为 $s$ 的另一个充分小的固定比例。由[任意外场的同号点裂 (2)](../../../ising-to-o-n/work/xy-cft/amplitude/split.md#结论)，在外场距离参数取 $\lfloor R/2\rfloor$ 时，
$$
            M(f',f')\le C w^2 (l/s)^\alpha
                           \le c_0^2 a_R^2/4
$$
可取 $0<\alpha<D_2-2\Delta$。各尺度取整只须在开始时把常数留出余量。由反射和 (7)，$K_h(u,f')=K_h(v,f')\ge c_0 a_R/2$，故 (6) 给
$$
                   T_R\mathbb E_{uv} (F'_A)^2
                                  \ge c_0^2 a_R^2/8 .               \tag{8}
$$
这里 $F'_A$ 表示按 $f'$ 取的簇质量。

有 $G(f',f')\le C_K a_R^2$，$m_{f'}\le C_K a_R$。由[联合矩 (1)](cluster.md#奇次磁矩)的偶次版本及实色逐路配对，
$$
          T_R\mathbb E_{uv} (F'_A)^4\le C_K
                        \langle X_{f'}^4\rangle_h\le C'_K a_R^4 .
$$
最后一步给每对普通互配付 $G(f',f')$、每枚接场腿付 $m_{f'}$。对质量 $T_R$ 的非归一簇测度先用 (8) 扣掉 $F'_A< c_K a_R$ 的部分，再对其余部分用 Cauchy，得到 $T_R\Pr_{uv}(F'_A\ge c_K a_R)\ge c'_K$。只用 $T_R\le K$ 即可转回概率。由于 $|S_R|$ 与该方块面积之比至多为 $C_K$，得 (2)。

## 坏步的密度

由 (1) 有 $d(T^*)\le d(P^*)$。另一方面，[曲率下跌](../../../ising-to-o-n/work/continuity/charge-frequency.md#曲率的下跌)给固定步距的
$$
           \sum_{i=d+2}^{n}
              \left(\log\frac{1+T^*_{i-d}}{1+T^*_i}\right)_+
                      \le C_d n .
$$
此处 $d=6$ 也可直接把步距三的式子用两次。给 $K,L$ 固定，除去 $T_i^*>K$ 或上述比超过 $L$ 的指标，较早的曲率至多为 $L(1+K)$，于是 (2) 给同一个 $P^*$ 上界。后一类坏指标的比例至多 $C_d/\log L$。沿 $T^*>K$ 实现下密度的前缀取下极限，再让 $L,K$ 先后增大，得反向不等式。全尺度版本直接用 (1)、(2)，有限多个起始格距的横向贯穿概率为正。
