# 保持磁场和角流单位的局部转角

**研究推导，待复核。** 采用[常数定标](unit.md)的三维临界自由 XY、W 和上游结果。固定整份全格 Gibbs 态及原生自旋 $s_x=(\cos\theta_x,\sin\theta_x)$。以下只改变从这份态读取的观测量。两种[一圈公式](../xy-cft/stress/fixed.md#两个测试)记为 $X_D=P_1-P_2,\ X_F=F_{12}$，极化为 $A_D,A_F$。

## 结论

给定任意 $(b_D,b_F)\in\mathbb R^2$ 和 $\epsilon>0$，存在一枚实光滑局部函数 $B$，满足 $\|B\|_\infty<\epsilon$，在空间立方群下不变，在内部 $O(2)$ 下按行列式变换。定义
$$
    \widetilde\theta_x=\theta_x+B_x,\qquad B_x=\tau_x B,\qquad
    \widetilde s_x=(\cos\widetilde\theta_x,\sin\widetilde\theta_x).
$$
支撑半径有限，可依赖这三个参数。选定后在所有格距上使用同一枚函数。将 $\widetilde s$ 代入一圈公式，并取正向键 $\widetilde j_i=\beta_\chi\sin(\widetilde\theta_{e_i}-\widetilde\theta_0)$。在全部正实格距 $a\downarrow0$ 有
$$
 \boxed{\begin{aligned}
          z(a)\widetilde s &\longrightarrow \Phi,\\
          a^{-2}\widetilde j_i &\longrightarrow J_i,\\
          a^{-3}\widetilde X_\tau &\longrightarrow -b_\tau T(A_\tau)
                            \qquad(\tau=D,F).
 \end{aligned}}                                                     \tag{1}
$$
这里使用原来的 $z(a)$ 和 $\beta_\chi$，不再调单位。三行可在任意有限个互离槽的混合核中共用，含原场及固定阶位置差商。磁场另有分布值场律及全部磁窗矩的收敛，一流与任意磁窗也允许重叠。因此连续场及其内部旋转 Ward 作用均保留。$b_\tau=0$ 时相应的固定模板有严格余幂。

这一结论适用于单位圆值的**有限范围读数**。$\widetilde s_x$ 可以读许多原格站点，故这里没有构造原生单站自旋的反例。

## 三种投影

记 $z_R=z(1/R)$，磁单位取每个实分量二点系数一。由[全实格距的标度及严格幂](../xy-cft/normalization.md#全列给出的严格改进)，$z_R=R^{\Delta+o(1)}$，$1/2<\Delta<3/4$。特别
$$
                        z_R^4/R^3=o(1).                            \tag{2}
$$

令 $V_D,V_F$ 为两种无迹矩阵空间，带矩阵内积。以 $\mathcal L_\tau=l_\tau\mathscr L_\tau$ 记[有号泛函](../xy-cft/stress/dual.md)乘[常数单位](unit.md#两个立方分量的常数定标)。对应极化 $A$ 的模板 $X(A)$ 满足 $\mathcal L_\tau(X(A))=L_X A$。流用[单分量泛函](length.md#单分量的有号泛函) $\Lambda_i$。这两类泛函均平移不变。在半径 $h$ 盒内，对任意有界局部 $Y$ 有
$$
     |\mathcal L_\tau(Y)|\lesssim h^3 m_h(Y),\qquad
     |\Lambda_i(Y)|\lesssim h^2 m_h(Y).                            \tag{3}
$$
其中 $m_h$ 是在 $Q_{4h}$ 自由盒中给定 $\partial Q_h$ 的一阶预测范数。先取内部及空间类型的投影只多付固定常数。

磁投影用[真边缘首荷 (1)–(2)](../xy-cft/aperture/principal.md#两种真实预测)。把二维向量视作复数，记原生自旋为 $Z_x=e^{i\theta_x}$，$a_h^2=E[s_0\cdot s_{h e_1}]\asymp z_h^{-2}$。该文读 $\partial Q_h$ 的有界首荷函数在此记作 $D_h$。对支在 $Q_h$ 的内部向量读数 $Y$，令
$$
         M(Y)=a_h^{-1} E[Y\overline{D_h}],\qquad
         |M(Y)|\lesssim z_h\|E[Y\mid \partial Q_h]\|_1 .           \tag{4}
$$
这里及下文没有自由盒下标的期望取全格态。由远腿定义、内部反射及鞅相容性，$M$ 为实数，不依赖所用足够大的 $h$，且 $M(Z_x)=1$。对固定 $h,Y$，$\mathcal Y_l$ 为 $Q_l$ 整壁及外部，有某个 $\kappa>0$ 使每个固定 $1\le p<\infty$ 都有
$$
       \|E[Y-M(Y)Z_0\mid\mathcal Y_l]\|_p
                    \le C_{h,Y,p} a_l\, l^{-\kappa}.               \tag{5}
$$
事实上将首荷密度近似与 $Y$ 配对。真空项及同号荷项消失，另一项为 $M(Y)E[Z_0\mid\mathcal Y_l]$。有界测试的差由平方根密度差控制，给出 (5)。原生磁点本身的预测范数为 $O(a_l)$。

## 远处的三个模板

令 $\mathcal G$ 为全立方群，$\Pi_\tau$ 为矩阵正交投影，$d_D=e_1,\ d_F=e_1+e_2$。置 $P_d=\widehat d\,\widehat d^{\,t}$。对 $A\in V_\tau$ 取
$$
 \begin{aligned}
       U_{R,\tau}(A)
         &=\frac{z_R^2}{c_\tau R^3|\mathcal G|}
           \sum_{g\in\mathcal G}(A:P_{g d_\tau})\,
                  s_{-R g d_\tau}\cdot s_{R g d_\tau},\\
       c_\tau
         &=\frac{16\pi B_{\rm mag}}{3\Delta}
              (2|d_\tau|)^{3-2\Delta}
              \frac{|\Pi_\tau P_{d_\tau}|^2}{\dim V_\tau}>0 .
 \end{aligned}
$$
这里 $B_{\rm mag}$ 是[移动磁点对 (6)](../xy-cft/stress/moving.md#移动的磁点对)中的自旋二质量 $B$。由该式和常数定标，
$$
                  \mathcal L_\tau(U_{R,\tau}(A))\longrightarrow A .
                                                                    \tag{6}
$$
确实轨道上 $\Pi_\tau P_{gd_\tau}$ 的二阶矩是 $V_\tau$ 上的标量算子，取迹即得 $c_\tau$ 中的末因子。另一型的投影为零。

用 $[x,y]=\det(s_x,s_y)$，取
$$
       V_{R,i}=\frac{[-R e_i,R e_i]}{F_i(2R e_i)},\qquad
       W_R=\frac16\sum_{|d|=1}[0,Rd].
$$
由[整数弦 (2)–(3)](length.md#结论)，$\Lambda_j(V_{R,i})=\delta_{ij}$，$\|V_{R,i}\|_\infty\lesssim z_R^2/R^2$。$W_R$ 用于磁投影。

以下均取 $h=32R$。说明一种通用的计价法，分别适用于 (3) 的自由盒外壁及 (4) 的全格外壁。若一项是原点固定邻域的一枚有界函数 $H$ 乘 $k$ 枚磁分量，后者与原点及彼此都隔 $cR$，则在外壁上的一阶预测至多 $C_H z_R^{-k}$。若 $E H=0$，可改为 $o(z_R^{-k})$。只须在各端先取半径 $\lfloor c'R\rfloor$ 的互离小盒，给定壁外后相乘，再用[零场续接 (1)](../xy-cft/screen/period.md#单镜范数给周期二点及任意远端铁磁续接的上界)对大壁上的模一测试切盒。每个磁点付 $O(z_R^{-1})$，中心的减均值函数由[完整外部预测 (3)](../xy-cft/aperture/kernel.md#完整外部预测)付 $o(1)$。中心化始终用全格均值。这一估计也适用于固定个格步的平移。

## 四个转角参数

记 $C_d=s_0\cdot s_d,\ S_d=[0,d],\ S_d^+=S_d+S_{-d}$。定义
$$
 \begin{aligned}
     H_D(A)&=\sum_i A_{ii}S_{e_i}^+,\\
     H_F(A)&=2\sum_{i<j} A_{ij}
                   (S_{e_i+e_j}^+-S_{e_i-e_j}^+),\\
     H_i^J&=\beta_\chi(C_{-e_i}-C_{e_i}).
 \end{aligned}
$$
前两份在内部按行列式、在空间按相应矩阵型变化，第三份为内部不变的空间向量。取 $V_\tau$ 的实正交归一基 $\mathcal B_\tau$。对 $t=(t_D,t_F,t_J,t_M)$ 取
$$
  B=B_{R,t}=
      \sum_{\tau=D,F}t_\tau\sum_{E\in\mathcal B_\tau}
                       H_\tau(E)U_{R,\tau}(E)
       +\frac{t_J}{R}\sum_i H_i^J V_{R,i}
       +t_M\frac{z_R}{R^3} W_R .                                   \tag{7}
$$
这满足所要求的全部对称性。在任意固定有界参数球上，$B$ 和参数一阶导数的上确界均为 $O(z_R^2/R^3)$。

写 $\delta$ 表在 $B=0$ 沿 (7) 的一次变化。对一枚弦有
$$
  \delta C_d=S_d(B_0-B_d),\qquad
  \delta S_d=C_d(B_d-B_0).
$$
在平移不变泛函中，前式等于 $B_0 S_d^+$，后式等于 $B_0(C_{-d}-C_d)$。尤其 $D$ 的前后键平均只给一份 $S_{e_i}^+$，$F$ 的四个入射面也只给一份对角差。因此
$$
 \begin{aligned}
   \mathcal L_\sigma(\delta X_\sigma)
               &=\mathcal L_\sigma(BH_\sigma(A_\sigma)),\\
   \Lambda_i(\delta j_i)&=\Lambda_i(BH_i^J),\\
   \delta s_0&=B\,\mathsf R s_0,\qquad
                    \mathsf R(s^1,s^2)=(-s^2,s^1).
 \end{aligned}                                                      \tag{8}
$$

对每个固定 $R,t$，以 $\widetilde L_\tau$ 表改后的一圈系数。改后的正向键在各方向有相同的投影单位 $\widetilde c=\Lambda_i(\widetilde j_i)$。在有界参数球上有 $C^1$ 一致极限
$$
 \boxed{\quad
 \begin{pmatrix}
     \widetilde L_D-L_{X_D}\\
     \widetilde L_F-L_{X_F}\\
     R(\widetilde c-1)\\
     (R^3/z_R)(M(\widetilde s_0)-1)
 \end{pmatrix}
  =
 \begin{pmatrix}
       v_D t_D\\ v_F t_F\\ v_J t_J\\ t_M/2
 \end{pmatrix}+o(1),\qquad v_D,v_F,v_J>0 .
 \quad}                                                            \tag{9}
$$

逐项证明如下。

* 按 (3)–(4)，左边四个分量的线性泛函连同写出的尺度至多收 $C R^3$ 倍外壁预测费用。每个原函数及其参数一阶导数，减去常数和线性项后都由 $C z_R^4/R^6$ 上盖。故 (2) 使非线性余项和一阶导数都是 $o(1)$。
* 对 (8) 右边代入 (7)。含 $U_{R,\tau}$ 或 $V_{R,i}$ 的项有两枚远磁腿，系数为 $O(z_R^2/R^3)$。含 $W_R$ 的项有一枚远磁腿，系数为 $O(z_R/R^3)$。按前述计价法，每项中心固定因子均可用全格均值代替，四个分量连同尺度的误差都是 $o(1)$。
* 按立方群正交性，
    $$
       E[H_\tau(E)H_\sigma(A)]
          =\delta_{\tau\sigma}v_\tau(E:A),\qquad
       E[H_i^J H_j^J]=v_J\delta_{ij}.
    $$
    交叉项为零，或由内部反射，或因中心有奇数枚磁腿。每种 $H$ 都有非零三角多项式分量，固定盒边缘有严格正密度，故方差常数严格正。用 (6) 和 $V_{R,i}$ 的精确单位即得前三行。
* 末行用 $[0,Rd]=(\mathsf R s_0)\cdot s_{Rd}$ 和 $E[(\mathsf R s_0)(\mathsf R s_0)^t]=I/2$。剩余各磁点均有 $M(s_{Rd})=1$，得到 $t_M/2$。

取右端对角线性映射为 $D$，目标向量为 $b=(b_D-L_{X_D},b_F-L_{X_F},0,0)$。在 $D^{-1}b$ 的闭单位球上，若 (9) 的误差记作 $e_R(t)$，则 $t\mapsto D^{-1}(b-e_R(t))$ 对充分大 $R$ 为球内压缩。其不动点精确给出目标。还可取 $R$ 充分大使 (7) 的模小于 $\epsilon$。自此固定 $R,t$。

## 全实格距及重叠磁窗

先用 (5) 处理 $\widetilde s_0-s_0$。对距离 $2l$ 的同型反射平方，在两端各取半径 $\lfloor l/4\rfloor$ 的盒。给定两盒的外部后，两个预测相乘。用 (5) 的二阶范数得到单镜范数 $O(a_l l^{-\kappa})$。由[单镜到自由壁 (11)](../xy-cft/screen/crossbox.md#任意幂的传递)，取外幂充分大，$m_l$ 也有此界。相同方法给 $\widetilde s_0$ 的 $m_l=O(a_l)$。改后流的前后键平均精确属于第 $i$ 轴单奇类型。由[流投影的余幂及去居中](length.md#去掉远端的居中)，$\widetilde c=1$ 给 $m_l(\widetilde j_i-j_i)=O(l^{-2-\eta})$，某个 $\eta>0$。去居中的依据是内部行列式部分有超一次预测，整体一阶格差再多一幂。两枚固定新应力直接用[常数定标和统一消元](unit.md)。在分离位置逐槽用[多盒估计](../xy-cft/screen/period.md)及[多槽差商](../xy-cft/stress/multiple.md)，得到 (1)。所有半径可按相应格距倒数取整，由 $z(a)\asymp z_{\lfloor1/a\rfloor}$ 可见上述替换误差沿全部实格距消失。

磁窗及一流用[单流插入 (1)–(3)](insertion.md)的积分法。具体地，固定支撑半径后，在最近邻标签格距 $d$ 足够大时，每个标签取半径 $\lfloor c d\rfloor$ 的小盒，各盒互离。最近距离太小的标签留在这些盒的外部，仅付固定上确界。先预测再切盒，在有界物理区域每枚定标磁腿付 $C(a+r)^{-\gamma}$，每枚定标流付 $C(a+r)^{-2}$，其中 $r$ 为各自最近物理标签距离，$\Delta<\gamma<3/4$。磁腿费用来自正则变化。原生和新读数可以混用，常数允许依赖固定的 $R,t$。按所引最近点积分，纯磁和至多一流均在局部 $L^{12/11}$ 强收敛，任意重叠磁窗的单流梯度测试给相同的连续 Ward 式。

在全空间只须把每个 $r$ 换成 $\min(r,1)$，半径同时限在 $c/a$ 以内。与 Schwartz 测试相乘后仍可积，沿最近点图逐叶积分时，短边用局部幂，长边用测试的可积尾。对每个实 Schwartz 窗，改后磁场减原场的所有偶次矩均趋零，二阶界由一个共同的 Schwartz 半范数控制。故差场在温和分布空间趋于零律，亦可用核空间的特征泛函连续性定理。由此有联合场律和全部磁窗矩的声明。

## 原生角的作用范围

固定原格速度表 $f$ 时，改后角的实际微分是
$$
        \delta_f\widetilde\theta_x=f(x)+
           \sum_y (f(y)-f(x))\,\partial_{\theta_y} B_x .
$$
共同转角时附加项消失。若要求对**每张**有限支撑速度表都精确给 $f(x)$，则所有偏导数都为零，$B$ 只能是常数。原生 Gibbs 权的一阶相位导数仍用 $j_i$。改后正弦在 (1) 中有同一极限，并未把它认作原权重的相位导数。特别地，(9) 排除了仅凭连续联合场、内部 Ward 单位及局部单位圆值来决定一圈符号的推断。对原生单站键差及面元差，两个正号仍须另证。
