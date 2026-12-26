# 硬角预测允许同时读精确稀疏角和整张白表

**条件原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，假设 W、H。在[外壁角](stellar.md)的图上，$\partial Q_R$ 接为同一自由角 $\theta_*$，$R\ge C_0s$，$C_0$ 足够大。$1\le r\le s$，在 $Q_s$ 上同时读

* 任意确定的 $S$ 上全部真角，位置间距至少 $b=c_0\chi_r^{1/3}$，$c_0>0$ 固定。
* 各处独立的标准双色高斯加 $c_xs_x$，$0\le c_x\le C_1/\sqrt{\chi_r}$。

记整表为 $Y$，可作任意私有降级。允许直接保留高斯表和真角。共用位置时高斯数据可由真角生成，在证明中略去。

## 结论

令 $V_k=E|E[z_*^k\mid Y]|^2$，$\tau_k=\tau_k(2s,R)$，$h_1=a_R/a_s,\ h_2=b_R/b_s$，$a_s,b_s$ 为[原格磁单位](axial.md)。置
$$
                   L=\frac{\chi_s a_r}{\chi_r a_s} .
$$
则
$$
 \boxed{\qquad
           V_1\le C L\,\tau_1 h_1,\qquad
         \sum_{j\ge2}V_j\le C L^2\,\tau_2 h_2 .
        \qquad}                                                      \tag{1}
$$
常数只依赖模型、$c_0,C_1$。若 $t=\chi_s/\chi_r$，则对 $1/2<\Delta<\nu<3/4$ 有
$$
                c\le L\le C_\nu t^{1+\nu/(3-2\nu)}
$$
由正规变化即可。这与[只有白报告](sector.md)的幂相同。$S$ 的表长可以达到 $s^3/\chi_r$ 量级。对[硬端指数亏损扰动](../witten/bias.md)，在[多项式剂量 (5)](sector.md#亏损扰动的多项式剂量)的范围，整表的归一响应仍以尺度比的严格负幂趋零。具体地，$t$ 至多为该文的 $B_n^\eta$，其中 $B_n=R/s$，按同一估计即可。

## 圆盘延拓

取 $k=1,2$。$f(Y)=E[\bar z_*^k\mid Y]$ 采用模型的真实核。记 $H=E[\bar z_*^k\mid s_{Q_{2s}}]$，故 $f(Y)=E[H\mid Y]$，$|H|\le\tau_k$，只读 $\partial Q_{2s}$。对每个 $x\in S$，将 $f$ 作为该角的函数作 Poisson 圆盘延拓。对点 $w=\rho e^{\mathrm i\phi}$，$0\le\rho\le1$，即
$$
                \sum_{m\in\mathbb Z} f_m \rho^{|m|}e^{\mathrm im\phi}.
$$
这是对圆周作保持 Haar 概率的私有卷积，$\rho=1$ 时不作改动。一次或二次 $D_x=\partial_{w_x^1}+\mathrm i\partial_{w_x^2}$ 作用后只留负频，并产生至多 $C(1+|m|)^2$ 的因子。因此对每个已求导的角，可以先对角函数作四次角度导数取上确界，乘固定常数即可上盖对应的圆盘导数。多处时对各处分别使用。

对高斯位置 $x$，把 $w_x$ 代入 $c_xw_x+N_x$ 再对噪声取平均。将所得函数记作 $F(w)$。在单位角表上 $F$ 即原估计量对高斯噪声的平均。用[同号插入的正测度 (2)](polar.md#恒等式)，
$$
                 V_k=\sum_{\mathbf i\in Q_s^k}
                      \int E_{P_p}[(D_{i_1}\cdots D_{i_k}F)(p s)]
                                      \,dW_{\mathbf i}(p).          \tag{2}
$$
这里 $p s$ 中 $s$ 表单位自旋表。为核实边界正则性，可先在各角作有限 Fourier 截断，其延拓是多项式。原测试连续光滑，有限实验中各固定阶导数一致有界。对角导数，这用已知其余全部自旋时这些位置的 Gibbs 密度的正下界及导数上界，因同点高斯已略去。高斯方向求导只插入有界的自旋。故对所有角先取充分高阶导数，有限表上 Fourier 系数的加权绝对和可收敛到任意预定阶，得到 (2)。

## 余图中的一、二次导数

取[稀疏角错配](needle.md)的 $\sigma,\nu$。设 $\delta_x=\operatorname{dist}(x,S)$，空集距离为无穷大。定义
$$
          U_x=\begin{cases}
                  1,&x\in S,\\
                  1+(r^\sigma/\delta_x)^{\nu/\sigma},&x\notin S ,
               \end{cases}
          \qquad
          w_x=\begin{cases}
                  1,&x\in S,\\
                  c_x^2,&x\notin S .
               \end{cases}
$$
在 $k=1$ 时取 $d=s$，$k=2$ 时取 $d=\max(1,\min(s,|i_1-i_2|_\infty))$。则除两端同在一枚真角外，
$$
  E_{P_p}\big|(D_{i_1}\cdots D_{i_k}F)(p s)\big|
       \le C\tau_k\prod_{\alpha=1}^k
            \left(w_{i_\alpha} U_{i_\alpha} a_{\min(r,d)}\right).   \tag{3}
$$
同一真角上两次求导只用 $C\tau_2$。给出细节。

固定端点表 $\mathbf i$。先把需作圆盘导数的真角位置集合 $E$ 留出，其余真角按 $p$ 处的 Poisson 核传出。实际数据为 $P_p$ 下这些传出值和信号 $c_x p_xs_x$ 加噪声。计算 $f$ 时仍用未削弱图和原数据模型。记 $P'$ 为模型在这批已给值下的后验。$x\notin S$ 的每次求导将先从信号提出 $c_x$，再对 $f$ 的高斯变量求导。这一步以另一个 $c_x$ 乘模型条件累积量，见[后验导数 (2)](sector.md#用方向导数读真实后验)。累积量的标签为 $H$ 和所有已求导的高斯位置的单位复自旋。

现在把 $E$ 中角的原值写成 $\psi$，先不对它们作延拓。计算上述累积量所用的每个条件矩，对 $P'$ 的表达式为
$$
             \frac{E_{P'}[B\prod_{x\in E}\delta_{\psi_x}(\theta_x)]}
                  {E_{P'}[\prod_{x\in E}\delta_{\psi_x}(\theta_x)]}.
$$
这里 $\delta$ 按 Haar 概率表示密度核，$B$ 是刚才标签的一个子积，包括可能的 $H$。分母有固定正下界，因为给出其余全部自旋后 $E$ 上的角仍满足单点或两点有限能量，对报告再平均即可。若 $d<8$ 或 $r$ 有界，这些密度和任意固定次角导数同样有上界，保留 $H$ 时另乘 $\tau_k$。这给出所需粗界，也处理两端重合。

其余情形，将每个 $\delta_{\psi_x}$ 写成 $1+(\delta_{\psi_x}-1)$。考虑一个展开项，取到非恒定部分的每个 $x$，以及 $B$ 中每个高斯位置，分别作[错配估计 (1)](needle.md#模型和数据)的一根。所用 $S$ 在该估计中是 $S\setminus E$。取半径
$$
       R_x=\max\left(1,\left\lfloor
              c\min\big\{r,d,\operatorname{dist}(x,S\setminus E)^{1/\sigma}
                 \big\}\right\rfloor\right)
$$
其中 $c$ 固定充分小。开盒不交。若 $x\in E$，到 $S\setminus E$ 至少相距 $b$，而 $r^\sigma\lesssim b$。故每根的费用 $a_{R_x}$ 均至多 $C a_{\min(r,d)} U_x$。真角位置因已留出，可用该文放大的非零谐波，故 $\delta_{\psi_x}-1$ 的每个固定阶导数求和仍付同一费用，可先对所有 $\psi$ 取上确界再取实际数据的固定阶范数。$H$ 在所有小盒外，用外权。

把商式、累积量及角导数展开。每枚高斯位置恰在某一矩中出现。每个 $E$ 中的角只要作了角度导数，至少在一个因子中按非恒定部分出现。若同一角重复计入，只须保留一次小盒费用，其它用 $a_{R_x}\le C$。因而按 Hölder 和圆盘导数的四阶控制得到 (3)。此处的错配估计是对每个确定的 $p$ 先使用，没有按看见报告后的选择修改 $p$。

## 位置和

有
$$
       \sum_{x\notin S,\ x\in Q_s} U_x^2\le C s^3,\qquad
       \sum_{x\in Q_s} w_x U_x\le C s^3/\chi_r .                    \tag{4}
$$
事实上 $2\nu/\sigma<3$，每枚真角周围距离 $r^\sigma$ 内的平方和至多 $C r^{3\sigma}$，且 $|S|\le C s^3/\chi_r$、$r^{3\sigma}\le C\chi_r$。由 (2)、(3) 及单腿的总质量 $O(a_R)$，这给 $V_1\le C\tau_1 a_R a_r s^3/\chi_r$。

两腿总质量由[两枚接场腿](axial.md#一次选出所需的接场端)至多 $C b_R a_d^2/b_d$。对除同一枚真角外的各对，连同 (3) 的两份磁单位，有
$$
       (b_R a_d^2/b_d)\,a_{\min(r,d)}^2
                      \le C h_2 a_s^2 a_r^2 (s/d)^{2\nu}.
$$
这里 $a_d^2/b_d\lesssim a_s^2/b_s$ 因 $D_2>2\Delta$。在所有格点对上，核 $(s/d)^{2\nu}$ 的行和及行平方和均为 $O(s^3)$。两端都是高斯位置时，用行和与 (4) 第一式。仅一端是真角时，对每个固定的真角用行平方和与 Cauchy。两端为不同真角时，按间距 $b$ 分档计数，限制在真角行的核和至多为 $Cs^3/\chi_r$。故这些对合计至多
$$
                C\tau_2 h_2 a_s^2 a_r^2(s^3/\chi_r)^2
                                       =C\tau_2 h_2 L^2 .
$$
同一枚真角的重复项总质量每对至多 $C b_R$，合计费用不超过 $C\tau_2 b_R s^3/\chi_r\le C'\tau_2 h_2 L^2$，这里 $b_s\lesssim a_s^2$。最后 $V_j\le\tau_j^2$，由[小接线](../smoothing/pin.md)与[谐波比值](../../os/terminal.md#两个方向的比较)，
$$
      \sum_{j\ge3}\tau_j^2\le C\tau_2^2\tau_1^2
             \le C\tau_2\tau_1^4
             \le C'\tau_2 h_2 ,
$$
因为 $\tau_1\lesssim(s/R)^\alpha$，$4\alpha>2>D_2$。这就完成 (1)。没有把格内全部真角或无间隔的高密度角表纳入。
