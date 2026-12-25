# 单个球谐次数上的零一预测

**研究推导，待复核。** 采用[逐频判据](mode.md)的假设，即三维自由 XY 在 $\beta_\chi$ 有一个相似协变的磁场极限，分量二点为 $|x-y|^{-q}$，$1<q=2\Delta<2$，无接触项。这里仍不需要球环 Markov 分隔。改用球面上相隔固定角距的两个区域，消去逐频判据要求的收敛速度。只需要任窄环带内有限个半径上的真磁迹。

## 判据

取固定 $\eta>0$。用独立公平符号 $\sigma=\pm1$ 标记内外两种方向。设
$$
  X^a_{t,s}(f)=\int_{S^2} f(u)e^{\sigma ts\Delta}
                   \Phi^a(e^{\sigma ts}u)\,d\omega(u),\qquad
                   1\le t\le1+\eta .
$$
在单位球面选一枚 $L^2(d\omega)$ 归一的 $\ell$ 次球谐函数 $Y$，令 $M=\Phi^a(Y)/\sqrt{\lambda_\ell}$，$\lambda_\ell$ 如[归一化公式](mode.md#归一化及预测)。于是 $E|M|^2=1$。设 $T\subset[1,1+\eta]$ 有限，令
$$
       p_{d,T}(s,\ell)=\sup_F
         \frac{|E[\sigma\overline M F]|}{\sqrt{E|F|^2}} ,
$$
$F$ 只取 $X_{t,s}^b(f)$ 的次数 $\le d$ 的复多项式，$t\in T$，$b$ 为任意分量，$f$ 为任意光滑球面窗。省略零分母。两个方向用相同系数及窗，不把 $\sigma$ 当作额外输入。上式是 $\sigma M$ 向多项式闭包的投影范数，至多为一。它不依赖单位向量 $Y$ 和颜色，因投影与所有空间及内部旋转对易，在此不可约空间上平方范数为单位阵的倍数。复球谐也可等价地在实空间作两份计算。

取
$$
                 \ell(s)=\left\lfloor\frac1{s\log(1/s)}\right\rfloor .
$$
若场共形，则反演使所有 $p_{d,T}$ 都为零。若不共形，则有一个固定奇数 $d$ 满足
$$
 \boxed{\qquad \sup_{T\text{ 有限}}\liminf_{s\downarrow0}
                              p_{d,T}(s,\ell(s))=1 .\qquad}             \tag{1}
$$
$T$ 在送 $s$ 到零前固定。故欲证共形，对每个固定 $d$ 只需将左边严格压在一以下，可以沿一列 $s$ 检验。这里不要求任何负幂速度。若改取 $s\ell\to\rho>0$，同样的下界为
$$
     \kappa_\Delta(\rho)=\frac1{\Gamma(1-\Delta)}
       \int_0^\infty t^{-\Delta} e^{-t-\rho^2/(4t)}\,dt >0 .             \tag{2}
$$

实际只需特定的多项式。它是一枚 $t=1$ 的同次球谐乘以远离其主要支撑的、固定阶局部偶磁词的带号和。格点尚缺排除 (1) 的估计。

## 北极方向读数

若非共形，由[一步交换判据中的有限层构造](../virial/step.md#有限层的非零信号)有固定偶数 $m$，固定一组互异整数高度 $k_i$ 及相应球面局部光滑窗。令 $L$ 为充分大的整数，将 $[1,1+\eta]$ 等分为 $L$ 段，以 $t_j$ 记各段中点。设 $h=c_0 s/L$，$c_0>0$ 充分小，使 $t_j+k_i h/s$ 均在所属段中央半段。它们与 $1$ 构成所需的有限集 $T_L$。在北极固定小球冠 $\{u_3>0.95\}$ 取间距 $C_0 h$ 的极大点集，在每点、每段放一份上述 $m$ 腿磁词，角宽按 $h$ 缩放，第 $i$ 腿从 $X_{t_j+k_i h/s,s}$ 读取，另乘 $h^\Delta$。共有 $N\asymp L h^{-2}$ 份，记作 $B_b^\sigma$。

由伸缩及旋转不变性，均值 $m_\sigma(h)$ 不依赖 $b$。对数半径整体平移 $\sigma st_j$ 无影响，故
$$
            a_h=(m_+(h)-m_-(h))/2=c h+O(h^2),\qquad c\ne0 .
$$
令
$$
     A^\sigma=(Na_h)^{-1}\sum_b[B_b^\sigma-(m_+(h)+m_-(h))/2] .
$$
它使用共同的数值系数，$E[A^\sigma\mid\sigma]=\sigma$。以下写 $E_\sigma$ 表示固定方向的场平均。两个词之间的距离以 $h$ 为单位记作 $D$，其协方差由[至少两条跨边](../../os/cluster.md)得 $O((1+D)^{-2q})$，邻近时用配对及曲面可积性。对同一词，半径 $D\ge1$ 内至多有 $C D^2\min(D,L)$ 个中心，故按二倍区间求和，
$$
 \operatorname{Var}_\sigma(A^\sigma)\le C\Lambda_q(L)/L,
 \qquad
 \Lambda_q(L)=
 \begin{cases}
 L^{3-2q},&2q<3,\\
 1+\log L,&2q=3,\\
 1,&2q>3.
 \end{cases}                                                          \tag{3}
$$
右边趋零。下面需要的是这个方向读数乘一枚高频磁腿后的二阶界。普通绝对值配对会失去球谐抵消。

## 赤道磁腿与远处读数

取最高权 $Y(u)=c_\ell(u_1+i u_2)^\ell$，令 $M_0=M$、$M_1^\sigma=X^a_{1,s}(Y)/\sqrt{\lambda_\ell}$。$\|Y\|_{L^2}=1$，$c_\ell=O((1+\ell)^{1/4})$，在 $|u_3|>1/10$ 指数小。对 $U,V$ 各自为 $M_0,M_1^\sigma$ 中任一，固定 $L$ 后有
$$
 \operatorname{Cov}_\sigma(\overline U V,A^\sigma)=o(1),\qquad
 \operatorname{Cov}_\sigma(\overline U V,(A^\sigma)^2)=o(1).          \tag{4}
$$
对 $s\ell\to\rho>0$ 和 (1) 指定的 $\ell(s)$ 均成立。这里协方差对已写出的随机变量取双线性形式。

为证明 (4)，先把 $A^\sigma$ 或 $(A^\sigma)^2$ 展开，分别只付出系数绝对值和 $O_L(s^{-1})$ 或 $O_L(s^{-2})$。余下只估与一份或两份北极磁词乘积的协方差。展开两枚赤道磁腿的积分，暂不含 $Y$ 及 $\lambda_\ell^{-1}$，记协方差核为 $C_s(u,v)$。每个赤道点都须向北极引出一条边，故
$$
     |C_s(u,v)|\lesssim_L s^q\qquad (|u_3|,|v_3|\le1/10).
$$
方位余处因 $Y$ 的指数衰减可忽略，配对上界在全空间积分仅需固定多项式增长。具体地，赤道腿与北极窗的任意一条边单独积分至多 $C h^{-\Delta}$，赤道腿互配则球面二点积分有界。

另有以 $u$ 的经度 $\phi$ 求导的估计
$$
         |\partial_\phi^k C_s(u,v)|\le C_{k,L} D^{-q-k},
                   \qquad D=|u-v|\ge 10s                              \tag{5}
$$
（只在上述赤道区域）。取一个将 $u$ 和其余点分开的反射面。具体地，若 $D$ 很小，反射时间方向可取 $u+\epsilon(u-v)/D$ 归一化，$\epsilon>0$ 足够小且固定。它对北极保留固定间隙，对 $v$ 留至少 $cD$ 的间隙。若两腿半径不同，当 $D/s$ 充分大时仍如此，以下只需 $D/s\to\infty$，(5) 的 $10$ 可换为充分大常数。若 $D$ 不小直接用 $u$。反射两端各留 $c'D$ 的空隙，单腿反射范数至多 $C D^{-\Delta}$。另一侧反射范数也至多 $C_L D^{-\Delta}$，因为只有一枚 $v$ 腿及其镜像未按北极窗单位归一。若这两枚腿互配，只花 $O(D^{-q})$，若与其它腿配则角距固定或跨过反射面，各花至多 $O(D^{-\Delta})$。其余北极窗配对均有界。对上述方向附近开锥中的每个时间方向作有隙转移求导，$k$ 阶代价 $C_k D^{-k}$，如[首腿远处导数](mode.md#在一枚磁腿方向上作傅里叶变换)取混合导数，得到 (5)。协方差中减去的乘积满足同样估计。

取 $2-q<\alpha<1$，令 $\delta=s^\alpha$。在 $D\le2\delta$ 用第一条界。$|Y|$ 取绝对值后，用球冠指标核的 $L^2$ 算子范数至多 $C\delta^2$。包含 $A^2$ 的最坏系数在内，代价为
$$
             C_L s^{-2}\lambda_\ell^{-1}s^q\delta^2
                   \lesssim_L s^{2q-4+2\alpha}=o(1).
$$
在 $D\ge\delta$ 用光滑切分，对 $e^{-i\ell\phi}$ 分部积分 $k$ 次，由 (5) 得至多
$$
             C_{k,L}s^{-2}\lambda_\ell^{-1}\delta^{-q}
                                 (\ell\delta)^{-k}=o(1)
$$
取充分大固定 $k$ 即可。经度导数不作用于 $|Y|$。这证 (4)。整个推导没有用带符号磁窗的高阶 Wick 界。

## 二点传输与结论

$E_\sigma|M_1^\sigma|^2=1$。由 Rodrigues 公式，同次球谐之间的配对为
$$
 E_\sigma[\overline M_0 M_1^\sigma]
   =\frac{\int_{-1}^1 (1-u^2)^\ell(\cosh s-u)^{-\ell-\Delta}\,du}
          {\int_{-1}^1 (1-u^2)^\ell(1-u)^{-\ell-\Delta}\,du}.
$$
按分母归一化后，$t=\ell(1-u)/2$ 的密度正比于 $t^{-\Delta}(1-t/\ell)^\ell$，$0<t<\ell$。额外权重 $(1+\ell(\cosh s-1)/(2t))^{-\ell-\Delta}$ 至多为一，支配收敛给出 (2)，其中 $\rho=0$ 时极限为一。

取 $F=M_1^\sigma A^\sigma$，次数 $d=m+1$。由 (3)、(4)，
$$
     E[\sigma\overline M_0 F]\to\kappa_\Delta(\rho),\qquad
     E|F|^2\le 1+C\Lambda_q(L)/L+o_L(1).
$$
先送 $s$ 至零，再增大固定的 $L$，即得 (1) 及 (2) 的预测下界。

这里的零一差距利用了方向可从多个远处磁窗同时读取。只取同一球面上的边际时方向不可读，不能直接用两半径的单步磁迹替代本判据。
