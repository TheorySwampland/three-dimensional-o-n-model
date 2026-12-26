# 正质量区间上真实压强对温度和实磁场联合光滑

**条件定理，研究推导待复核。** 采用[同列热压强](../thermal/bulk.md#结论和减除)的输入和单位，包括标准柱曲率上界、$d_0<2$ 的一阶热预测和 $\Delta_*<1$ 的磁尺度界。令
$$
      b=\beta_\chi-t/T_R,\qquad h=H/(R^3v_R),\qquad
      I=\{t>0:\mathfrak m(t)>0\}.
$$
这里 $\mathfrak m(t)=\lim_R Rm_{\rm ax}(b)$ 是[零外场的质量函数](../thermal/rate.md#同一升温列的真实质量)。允许 $I$ 为空。用全格临界态一个胞的方差 $q_R$ 作热真空减除，
$$
  \mathfrak P_R(t,H)=R^3[P_\infty(b,h)-P_\infty(\beta_\chi,0)]
                     +3t\bar E/p_R-\tfrac12 t^2 q_R .
$$
则
$$
          \boxed{\qquad
             \mathfrak P_R\longrightarrow\mathfrak P
                   \quad\text{在 }C^\infty_{\rm loc}(I\times\mathbb R).
               \qquad}                                              \tag{1}
$$
在非零的真实齐次磁场下也可逐次同时作两类微分。固定阶数的每一份混合导数可用一枚根胞和其余胞的连通导数求和，在紧子区间有一致的指数尾。沿 $H=0$ 此式与[零场热导数](../thermal/smooth.md)和[纯磁压强](field.md)相容。不声称对 $t$ 解析。

## 标记的局部导数

记 $C_z=Rz+\{0,\ldots,R-1\}^3$。用[实际温度上的局部增量](../thermal/repeat.md#结论)的 $S(f),Q(f,g),B(f)$ 和
$$
   S_z=T_R^{-1}\sum_{e^-\in C_z}(E_e-\bar E),\qquad
   F_z=(R^3v_R)^{-1}\sum_{x\in C_z}X_x,\qquad
            X_x=\cos\theta_x ,
$$
即 $S_z=S(\mathbf1_z)$，其中 $\mathbf1_z$ 按正向键的起点取指示。$\bar E$ 为全格临界单键均值，$q_R=Q(\mathbf1_0,\mathbf1_0)$。

给 $k\ge1$ 个标号，重复胞允许分别标号。每个标号在 $z_i$ 取 $A_i=-S_{z_i}$ 或 $F_{z_i}$，分别代表升温与纵场。定义
$$
          W(\mathbf u)=\log\mathbb E_{b,h}
                         \exp\!\left(\sum_{i=1}^k u_i A_i\right),
        \qquad
          D(z_1,\ldots,z_k)=\partial_1\cdots\partial_k W(0).
$$
对一阶热导数将 $D$ 换为 $D-t q_R$，对两枚纯热标号将 $D$ 换为 $D-\mathbf1_{\{z_1=z_2\}}q_R$，其余不变。修正后记为 $\widetilde D$。

在任意紧区间 $J\subset I,\ |H|\le H_0$，对充分大 $R$，由局部一致收敛有 $Rm_{\rm ax}(b)\ge a>0$。以下证明
$$
       |\widetilde D(z_1,\ldots,z_k)|
           \le C_{k,J,H_0}\exp\!\big(-c_{k,J,H_0}
                              \max_{i,j}|z_i-z_j|_\infty\big).      \tag{2}
$$
先作 $H\ge0$，负场由全局反号，每一磁标号多负号。全篇只取同一纵场方向。

## 用平移的棋盘取得复局部界

将 $k$ 枚标号放入边长 $\ell=C_k R$ 的格点棋盘，平移各方向的切口，使每个标号支撑离切口至少 $2R$，且完全在一个大胞中。取整数 $C_k\ge 16(k+1)$ 即可，因为每个投影在模 $\ell$ 意义上排除的切口至多 $6R+2$ 个。设非空大胞为 $D_\lambda$，其中热表
$$
         f_\lambda=-\sum_{i:\,A_i=-S_{z_i},\,C_{z_i}\subset D_\lambda}
                                              u_i\mathbf1_{z_i}.
$$
把该大胞内的指数插入记为
$$
       Y_\lambda=\exp\!\left(
           \sum_{i:\,C_{z_i}\subset D_\lambda}u_i A_i
             -\tfrac12 Q(f_\lambda,f_\lambda)+t B(f_\lambda)\right).
$$
符号 $+t B(f_\lambda)$ 来自所引页的 $a=-t$。在 $|u_i|\le1$ 有
$$
                        |\mathbb E_{b,h}\prod_\lambda Y_\lambda|
                                   \le C_{k,J,H_0}.                 \tag{3}
$$

确实在边长为 $2\ell$ 大倍数的环面上，用[镜像胞估计 (2)](../thermal/repeat.md#镜像胞的压强费用)的多胞形式。沿第一轴写成各板核 $K_j$ 的迹，板数 $m$ 为偶数。Schatten Hölder 给
$$
          |\operatorname{Tr}\prod_{j=1}^m K_j|
             \le \prod_{j=1}^m
                    (\operatorname{Tr}(K_j K_j^*)^{m/2})^{1/m}.
$$
用同一实场 $h$ 的真空迹归一，另两方向继续，得每个非空胞分别镜像复制、各取胞总数倒数次幂的乘积。空胞项为一。沿三轴缩至边长 $2\ell$ 后，每份因子至多
$$
 \left[
 \frac{ Z^{\rm per}_{2\ell}(b,0)
     \,\mathbb E_{2\ell,b,0}^{\rm per}
         \big(e^{h\sum_x X_x}Y_\lambda^{[8]}\big)}
       {\exp((2\ell)^3 P_{\infty}(b,h))}
 \right]^{1/8}.
$$
这是大环面趋于全格后的界。$Y_\lambda^{[8]}$ 含镜像的复共轭。分母下压至 $P_\infty(b,0)$，分子增加的齐次场只是小环面上有界的实际磁表。按[小环面实场与复热表](../thermal/pressure.md#环面上的热表)和[局部增量的反项比较](../thermal/repeat.md#复局部增量上界)，每份有一致上界。这里 $\ell/R$ 可依赖 $k$，两种尺度的换算只付固定常数。

为说明大环面可取到所用的自由态读数，固定 $R$ 及标记位置。给任意固定的有限余弦边与纵场实非负增量，用[局部对数增量 (1)](../thermal/increment.md)比较大环面与自由盒。两者含共同的近邻内盒，截至足够远的共同壳时，所需无场曲率趋零。增量在比较曲率时可随支撑接成共同一端而消失，剩余用[齐次远柱衰减](../thermal/strip.md#较远标准柱)。故这些实增量给相同极限。固定格距的有限组局部变量有界，实开集上的矩母函数唯一确定其联合律，给全部复插入同一极限。如此处理无需把非零磁场上的一般带相位极限作为额外输入。

(3) 左侧在原点为一，按 Cauchy 在统一小复邻域可取零值分支的对数。将其写成
$$
        \widetilde W=W-\tfrac12\sum_\lambda Q(f_\lambda,f_\lambda)
                               +t\sum_\lambda B(f_\lambda).
$$
它及任意固定阶局部导数有统一界。与 $\widetilde D$ 所需的修正之差只出现在一、二阶。此时
$$
       |B(\mathbf1_z)-q_R|\le C,\qquad
       |Q(\mathbf1_z,\mathbf1_{z'})|\le C\quad(z\ne z').
$$
第一项因 $B$ 用到临界距离 $R$ 的截断，与 $q_R$ 之差只含跨面或距离可比 $R$ 的配对；第二项对不同胞同理。跨面用[真空配对的面计数](../thermal/volume.md#归一化和尾部)，$d_0<2$ 足够，远距可直接用半径 $cR$ 的两份自由盒预测。因此 (2) 的无衰减版本已经成立。

## 实轴上的两组远处增量

令 $D_*=\max_{i,j}|z_i-z_j|_\infty$ 足够大。把标号分为非空两组 $A,B$，其中 $A$ 及其支撑包含在半径 $s$ 的盒中，$B$ 的支撑在相应同心盒的半径 $100s$ 以外，且 $s\ge c_k D_* R$。例如从一个实现直径的端点为心，在半径 $D_*R/4$ 以内取 $k$ 道连续半径比 $1000$ 的开环，其中一道没有其它标号中心，取环内一侧的中心为 $A$，其余为 $B$。$D_*$ 足够大保证可留出各支撑的宽度。两组之间也不再同属一个棋盘大胞。

在小实立方体 $0\le u_i\le u_0$ 上只作减键及加正纵场。计算
$$
          W(\mathbf u)-W(\mathbf u_A,0)
                       -W(0,\mathbf u_B)+W(0).
$$
它是两种外部图中同一局部增量 $\mathbf u_A$ 的对数压强差。按[任意同向背景的局部比较](../thermal/increment.md)，其绝对值由壳和支撑之间的无场曲率控制。所有中间耦合不超过 $b$，故可补至实际齐次 $b$。再用[六面比较](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)及[自由柱指数上界 (2)](../thermal/strip.md#较远标准柱)，此差至多
$$
                        C_k e^{-c_k s m_{\rm ax}(b)}
                             \le C_k' e^{-c'_k a D_*}.             \tag{4}
$$
把 $W$ 换成 $\widetilde W$ 差不变，因为修正均在一侧。若局部比较要求更大的固定半径比，可把环比同步增大。

现在每槽作一步正向差分，除以步长的 $k$ 次幂。用 (4) 控制差分，在 (3) 的对数邻域内用 $k+1$ 阶导数控制 Taylor 余量，得
$$
                |D|\le C_k(\delta^{-k}e^{-c_k'aD_*}+\delta).
$$
取 $\delta=u_0 e^{-c_k'aD_*/(k+1)}$ 即得 (2)。在这一远距情形 $\widetilde D=D$。证明只在实轴的加场和升温方向使用单调性，复域只用于局部有界性。

## 从局部导数到联合极限

固定 $R$，先在自由大盒上微分，令边长取 $R$ 的整数倍。每个胞按其起点收集实际存在的边。对指定 $k$ 个方向的归一压强导数，公式为对第一枚胞求平均，其余 $k-1$ 枚胞求和。一、二阶确定反项按上面的 $\widetilde D$ 计，边界少数缺键在固定 $R$ 时取极限不影响结果。此时有限盒也有 (2)，允许常数依赖 $R$。实际上 (4) 依然成立，把盒外删边看作共同内区的零边，缺失部分只减弱比较曲率。局部复域只用固定格距、固定胞数的有界变量，便得同样的指数尾，无需在盒壁使用棋盘。

固定有限批近胞，内部点的真实增量在离边界趋于无穷时收敛到全格自由增量，可用上节的实轴比较或有限余弦展开。故各阶导数有极限。以上固定格距导数界在实参数紧段统一，逐阶积分或用紧性即得真实压强的相应导数，
$$
            \partial_{d_1}\cdots\partial_{d_k}\mathfrak P_R(t,H)
                 =\sum_{z_2,\ldots,z_k}
                       \widetilde D(0,z_2,\ldots,z_k),
                 \qquad d_j\in\{t,H\}.                              \tag{5}
$$
这里 (5) 对有限个较小 $R$ 只在实际逆温为正且严格亚临界的区间使用。

由 (2) 及每个直径段至多 $C_k(1+D_*)^{3(k-1)}$ 个位置表，(5) 在上面的实紧集有与 $R$ 无关的任意固定阶界。已知[同列压强收敛](../thermal/bulk.md#结论和减除)，故各阶的实紧性和导数唯一性给 (1)，包括穿过 $H=0$ 的所有阶数。

固定任意一批标号的 $\widetilde D$ 本身也在原列有极限。对其局部增量的实非负参数，先把实际背景温度和纵场截到半径 $MR$，外面恢复临界零场，真空减除用同一批确定的反项。[局部比较](../thermal/increment.md)和 (4) 使两份对数增量之差至多 $C_k e^{-c_k a M}$。截断后的增量是两张[紧支热表和磁窗](../thermal/block.md#恢复任意剂量与磁窗)的压强差。近处公共热表与新改动槽的真空交叉项，在同胞用 $q_R$ 及确定的一阶修正抵消，跨胞项由[临界跨面配对极限](../thermal/bulk.md#从真实热力学极限到局部增量)得到。先令格距趋零、再令 $M\to\infty$，即得实系数函数的极限。由 (3) 在原图上的统一解析界，亦可仅用实正向差分和统一余项，传至任意固定阶。这给 (5) 的逐项极限及其指数尾。
