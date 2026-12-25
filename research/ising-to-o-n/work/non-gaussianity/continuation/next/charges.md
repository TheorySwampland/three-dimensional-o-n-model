# 按当前磁势给药时任意荷数的相对矩与预测误差

**研究推导，待复核。** 本页在[一访的锥微分](../../replica/terminal.md#无噪声参数的有限图不等式)和[最大方向的比较](../../replica/perron.md#在最优方向及其附近)上继续。对同一套可预测的单轴报告，同时控制任意次插入、任意相邻两次插入之比以及[桥偏置的预测增量](../../elliptic/forecast/innovation.md)。时间是下式 (1) 的时间，不能直接换成给定精度的报告。

取[二点势稿](maximum.md#锥稳定给出的三阶导数)的有限连通图、$N\ge3$、$X,Z,K$ 和允许的初始单轴权。令 $f\ge0$ 非零，给 $X$ 作该文 (4) 的报告，各处速率满足
$$
         0\le\lambda_j(t)\le f_j/(K(t)f)_j .                         \tag{1}
$$
这里 $K(t)$ 是当前横向二点。可处处取等号。取任意一列非零非负向量 $d_1,d_2,\ldots$，允许重复，记
$$
  F_k=\frac1{k!}\left\langle \prod_{\alpha=1}^k Z_{d_\alpha}
                                  \bar Z_f^k\right\rangle,\qquad
  F_0=1,\qquad M_k=F_{k+1}/F_k .
$$
尖括号始终指当前后验。给定横平面外的坐标后，角展开说明所有平衡矩非负，且只要各半径正就能把所有荷配对沿路径送走，故 $F_k>0$。$F_k$ 是报告鞅，乘积虽为复数，条件矩是实的。$M_k$ 在用 $F_k$ 倾斜的报告律下是鞅。

## 统一估计

用方括号表示二次变差，则
$$
 \boxed{\qquad
     d[\log F_k]\le 2k\,dt,\qquad d[\log M_k]\le 2\,dt .
       \qquad}                                                       \tag{2}
$$
第一式还可对任意确定的有限非负组合用，要求荷数相同且组合非零。第二式不随此前累计的荷数增加。若 $s\le t\le s+T$ 是有界停时，$\mathbb E_s$ 指给定 $s$ 时历史，$\gamma$ 为任意实数，则
$$
 \begin{aligned}
  \mathbb E_s(F_k(t)/F_k(s))^\gamma
        &\le \exp\{k[\gamma(\gamma-1)]_+T\},\\
  \mathbb E_s(M_k(t)/M_k(s))^\gamma
        &\le \exp\{(\gamma^2+|\gamma|(1+2\sqrt k))T\}.
 \end{aligned}                                                       \tag{3}
$$
第二行在 $F_k$ 偏置下可将指数改为 $[\gamma(\gamma-1)]_+T$。例如所有 $d_\alpha=e_i$ 时，$F_1=K_{if}$，$F_2=\langle Y_i W_iY_f W_f\rangle$，其中 $Y=\sqrt2\Re Z,W=\sqrt2\Im Z$，等式由平面转角平均得出。这就给出了一访的负矩，相对初值没有小振幅的损失。

## 换掉一根源

令 $\mathcal Z$ 为[二点势稿](maximum.md)的未归一配分，用 $p,q$ 作 $Z,\bar Z$ 的源，置
$$
  U_l=\partial_{p,d_1}\cdots\partial_{p,d_l}\mathcal Z,\qquad
  A_{lj}=\partial_{p_j}\log U_l .
$$
以后总在 $p=0,q=f$ 处取值。按平衡次数 $U_l=F_l\mathcal Z(0,0,b)$，$A_{0j}=K_{jf}$，所有 $A_{lj}\ge0$。$U_l$ 仍有实锥稳定逼近，沿闭锥方向微分可先取内锥方向，用一元对数导数的虚部及 Hurwitz，再取极限。对 $U_l$ 作二点势稿证明 (3) 的混合 Rayleigh 比较，第一方向是 $\partial_{p,d_{l+1}}$，第二方向是
$\partial_{p_j}-a\partial_{q_j}\pm\sqrt{2a}\partial_{b_j}$。除以 $M_l>0$，得
$$
  \pm\sqrt{2a}\,\partial_{b_j}\log M_l
      \le (A_{lj}-A_{l+1,j})+a\,\partial_{f_j}\log M_l,\quad a>0.     \tag{4}
$$
常数与一次系数分别非负。优化给出
$$
 \begin{aligned}
 |\partial_{b_j}\log M_l|^2
   &\le 2(A_{lj}-A_{l+1,j})\,\partial_{f_j}\log M_l,\\
 |\partial_{b_j}\log F_k|^2
   &\le 2(K_{jf}-A_{kj})\,\partial_{f_j}\log F_k .
 \end{aligned}                                                       \tag{5}
$$
第二行先将 (4) 从 $0$ 加至 $k-1$ 再优化。右边第一因子去掉减项后，对非负组合仍成立，因对数导数是逐份对数导数按值的凸组合。乘 $\lambda_j$ 求和，再用 $M_l,F_k$ 对 $f$ 分别一次及 $k$ 次齐次，即证 (2)。

记创新噪声下 $\log F_k$ 的系数向量为 $\xi_k$，$\eta_k=\xi_{k+1}-\xi_k$。$\log F_k$ 漂移为 $-|\xi_k|^2/2$，$\log M_k$ 漂移为 $-|\eta_k|^2/2-\xi_k\cdot\eta_k$。由 (2) 和指数鞅即得 (3)。

若处处取等号，可以先把后验方程限制在似然参数的紧集内，此时系数局部 Lipschitz，速率有上界。在任何有限时间内由 (2) 用 $d_1=e_j$，每个 $\log K_{jf}$ 都有有界总漂移及有界二次变差，故在可能的爆破时刻前有有限极限。点数有限，各速率不会发散，似然参数也有有限极限，遂可延拓。有限时段内先局部化再取限即可得到前述鞅公式，$F_k$ 本身有确定上界。特别地，令 $r_j(T)=\int_0^T\lambda_j(t)dt$ 为实际累计精度，对每个 $j$ 满足 $f_j>0$ 及每个 $T>0$，
$$
   \mathbb E\left(\frac{r_j(T) K_{jf}(0)}{T f_j}\right)^{\pm p}
                  \le e^{p(p+1)T}\qquad(p\ge1).                     \tag{6}
$$
确实对时间平均用 Jensen 再用 (3) 第一行即可。这里没有在空间上取最大值。

## 一条或多条桥偏置下的预测

以下 $d_\alpha=e_i$，$k\ge1$。记
$$
  \langle B\rangle_k=\frac{\langle B Z_i^k\bar Z_f^k\rangle}{k! F_k},
 \qquad y_k=\langle X_i\rangle_k,\qquad T^{(k)}_{ab}=\langle Z_a\bar Z_b\rangle_k .
$$
该期望只在给定的纵轴变量上当作正概率使用。$T^{(k)}$ 逐项非负，未必对称。则对于确定的 $t\ge s$，
$$
 \boxed{\displaystyle
   \mathbb E_s\left[\frac{F_k(t)^2}{F_{k+1}(t)}
                     (y_k(t)-y_k(s))^2\right]
     \le \frac{N(k+1)}{4k} F_{k-1}(s)\big(e^{4(t-s)}-1\big).
 }                                                                    \tag{7}
$$
特别 $k=1$ 时，只付 $O_N(t-s)$ 的短时费用，与 $F_1(s)^2/F_2(s)$ 无关。

**倾斜后的协方差。** 在配分上先微分 $\partial_{p_i}^k\partial_{q,f}^k$，再在 $p=q=0$ 施加两个闭锥方向
$$
 \partial_{p_i}-a\partial_{q_i}+\sqrt{2a}\,\partial_{b_i},
 \qquad
 \partial_{p_j}-c\partial_{q_j}\pm\sqrt{2c}\,\partial_{b_j}.
$$
第二类微分虽沿负锥，变号不影响对数导数。由于总荷平衡，仅有异号二点和纵向协方差留在 Rayleigh 式中，故
$$
 2\sqrt{ac}\,|\operatorname{Cov}_k(X_i,X_j)|
            \le cT^{(k)}_{ij}+aT^{(k)}_{ji}.
$$
取最优比即得协方差平方至多为 $T^{(k)}_{ij}T^{(k)}_{ji}$。该步对任何预先平衡的两组非负荷插入均成立。这里的同点插入还有
$$
 T^{(k)}_{ji}\le\frac{N}{2k}\frac{F_{k-1}}{F_k} A_{k-1,j}
     \le\frac{N}{2k}\frac{F_{k-1}}{F_k} K_{jf},\qquad
       \sum_j f_jT^{(k)}_{ij}=(k+1)F_{k+1}/F_k .
$$
首项在角度平均前提取 $|Z_i|^2\le N/2$，余下角度平均非负，系数按平衡次数核对。因而 (1) 给
$$
   \sum_j\lambda_j|\partial_{b_j} y_k|^2
       \le \frac{N(k+1)}{2k}\frac{F_{k-1}F_{k+1}}{F_k^2}.             \tag{8}
$$

**预测误差。** 令 $B=F_k(y_k-y_k(s))$、$J=F_{k+1}$。两者均为原律的报告鞅，因 $F_k y_k$ 是固定变量的条件平均。由商公式，$B^2/J$ 的漂移率为
$$
   \frac{F_k^2}{J}
    \left|\big(\sqrt{\lambda_j}\,\partial_{b_j}y_k\big)_j
                         -(y_k-y_k(s))\eta_k\right|^2
    \le \frac{N(k+1)}{k} F_{k-1}+4 B^2/J .
$$
使用了 (8) 及 (2)。乘以 $e^{-4(t-s)}$ 后积分，局部化用非负性及 Fatou，$F_{k-1}$ 取条件均值为 $F_{k-1}(s)$，即得 (7)。

## 与整轴读出的距离

以 $k=1$ 对照[逐批对偶的创新项](../../elliptic/forecast/innovation.md#各自截断)，先统一三根实轴的单位。这里左边给出同一种两时误差，但同一时刻各点的精度一般不同。若 $f$ 是立方盒指示，在内部点的初始速率量级为 $1/X_R$，(6) 比较的是其固定倍数的随机精度。若 $f$ 与读数盒分离，(1) 甚至不能在该盒给药。允许添一正窗时，要把新终窗的估计换回原来的一访。也不能令 $T\to\infty$ 后仍沿用 (3) 的常数。故没有得到[完整读前负矩](../../elliptic/forecast/bypass.md#结论)，也没有控制对偶式中的无穷时间积分。
