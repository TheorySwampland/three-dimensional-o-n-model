# 三维临界 XY 普通二点的严格幂次上界

**研究稿，待复核。** 三维最近邻铁磁 XY，零场，边权 $\exp[\beta\cos(\theta_x-\theta_y)]$，单点 Haar 概率。在 $\beta=\beta_\chi$ 先取全格自由极限。记 $z_x=e^{\mathrm i\theta_x}$，$|x|=|x|_\infty$，$Q_R=\{|x|\le R\}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \qquad X_R=\sum_{Q_R}G,\quad \mathcal B_R=\sum_{Q_R}G^2,\qquad a_R=X_R/R^3.
$$

## 结论

有只依赖模型的 $0<\varepsilon<1/2$ 和 $C<\infty$，使
$$
 \boxed{\qquad
 X_R\le C R^{2-\varepsilon},\quad
 G(x)\le C(1+|x|)^{-1-\varepsilon},\quad
 \mathcal B_R\le C R^{1-2\varepsilon}.
 \qquad}                                                              \tag{1}
$$
特别地 $G\in\ell^p(\mathbb Z^3)$ 对 $p>3/(1+\varepsilon)$ 成立。这里无需假定不存在高斯子列。与[此前的无条件速率 (1)](peakcount.md)相比，把迭代对数的指数因子改成严格的幂。本文没有给出任意两个半径间的 $X_R/X_r\lesssim (R/r)^{2-\varepsilon}$，也没有证明普通平方泡图与末尺度量可比。

关键在于[四点行列式](conedrop.md)中对 Wick 分解的使用可以只限于一次有界长度传递的终点。磁谱若下降太少，这些终点只会有少数例外。其余步骤付出行列式的代价。将全部代价与[荷二严格幂](chargedrop.md)比较。

## 磁谱与可用尺度

固定[高温侧轴向谱极限](exponent.md#轴向谱的单步降幅) $F$，置
$$
 S_j=2(1-\cos(2^{-j})) F(2^{-j}),\qquad
             d_j=\log_2(S_0/S_j).
$$
有 $S_j\asymp 2^{-2j}X_{2^j}$，$d_0=0$，$d_j$ 不减。固定非负光滑函数 $f$，支于 $[-5,5]^3$，在 $[-4,4]^3$ 至少为一。令 $M_j$ 是 $\sum_x f(x/2^j)z_x$ 除以自身二阶矩的平方根，记 $e_j=1-\langle |M_j|^4\rangle/2$。对任意 $\zeta>0$，存在 $\lambda_\zeta>0$ 和 $j_\zeta$，使
$$
          j\ge j_\zeta,\ e_j>\zeta
                  \quad\Longrightarrow\quad d_{j+1}-d_j\ge\lambda_\zeta .
                                                                         \tag{2}
$$
否则沿反例列 $S_{j+1}/S_j\to1$，由[一步平坦的场极限](exponent.md#一步几乎不降就见到高斯自由场)，紧性及矩收敛给出 $e_j\to0$ 的子列。这里使用 $\beta_\chi$ 处的可和侧逼近、轴谱比较、旋转不变性和无质量自由场判别。没有对任意其它尺度的磁四点作假设。

称 $j$ 为纪录，若 $j-d_j=\max_{0\le i\le j}(i-d_i)$。有两个性质。

* 在 $1,\ldots,n$ 中非纪录的个数至多 $d_n$。事实上历史最大值从零出发，每步至多上升一，末值至少为 $n-d_n$。
* 若 $s=2^j$ 为纪录半径，$X_l/X_s\lesssim l/s$ 对 $1\le l\le s$ 成立。对 $l=2^i$ 用 $d_j-d_i\le j-i$ 和 $X_l/X_s\lesssim 2^{-2(j-i)+d_j-d_i}$，再向上取整。故 $G(v)\asymp a_s$ 在每个固定比例区间 $c s\le |v|\le C s$ 上一致成立，且有[锥内轴差分下界 (3)](conedrop.md#纪录处的轴差分)。所引证明对纪录的唯一要求正是上述 $X_l/X_s$ 上界带某个固定正幂。具体地，先截掉 $Q_{\lfloor c_0s\rfloor}$ 内至多一半的质量，由轴向对数凸性传到固定倍数。轴向差分由单点预测和凸性控制，横向误差用联合谱锥控制。

## 单步传递只检验终点

固定充分大的末纪录 $n$，$D=2^n$。令
$$
 \begin{gathered}
 \mathcal Y=\{y:-102D\le y_l\le -98D,\ 1\le l\le3\},\qquad
 U_r=\{u:r\le u_1<5r/4,\ \delta r\le u_2,u_3<2\delta r\},\\
 T^y_{uv}=\langle z_0z_u\bar z_y\bar z_v\rangle/G(y),\qquad
 h_y(u)=T^y_{0u}/G(u),\qquad b_D=\sqrt{K((D/8)e_1)}/a_D .
 \end{gathered}
$$
$\delta$ 取锥内差分允许的固定小常数。$p_i$ 是 $\min_{y\in\mathcal Y} h_y(u)$ 在 $u\in U_{2^i}$ 上的上中位数。只用充分大纪录 $i\le n$。由[同号三角、逐腿反射及行列式 (4)–(6)](conedrop.md#一次行列式损失)，有
$$
 \begin{gathered}
     p_i\ge c_i>0,\qquad
     |h_y(u)-h_{y'}(u)|\le C b_D,\qquad p_n\le C b_D,\\
     p_j\ge c\,2^{-(j-i)}p_i\qquad (i<j\le n\text{ 均为纪录}).
 \end{gathered}                                                        \tag{3}
$$
这里 $c_i$ 可依赖起点，但不依赖 $n$，因 $h_y(u)\ge K(u)/(2G(u)^2)$。最后一式用 $T^y_{uv}\ge G(v-u)-G(v)G(y-u)/G(y)\gtrsim (r/s)a_s$，其中 $r=2^i,s=2^j,u\in U_r,v\in U_s$。

现证对任意固定正整数 $m$，可取 $\zeta_m>0$，使
$$
 i<j\le n\text{ 均为纪录},\qquad j-i\le m,\qquad e_j\le\zeta_m
      \quad\Longrightarrow\quad p_j\ge c\,p_i-C b_D .                 \tag{4}
$$
$c,C$ 与 $m$ 无关。写出[有界间距论证](conedrop.md#有界间距处用高斯四点)的定量版本。令 $y_0=(-100D,-100D,-100D)$，
$$
 \mathcal E(x,u',v')=G(y_0-x)G(v'-u')+G(v'-x)G(y_0-u')
                       -\langle z_x z_{u'}\bar z_{y_0}\bar z_{v'}\rangle .
$$
复 Wick 上界给 $\mathcal E\ge0$。按 $M_j$ 的三份窗权对 $x,u',v'$ 求和，由[固定同号插入 (1)](uniformtilt.md)取一枚 $y_0$ 腿，结果至多 $2\sqrt{e_j}\langle M_j\bar z_{y_0}\rangle\lesssim\sqrt{e_j}a_D/\sqrt{a_s}$。在 $Q_{4s}$ 内每个窗权至少 $c/(s^3\sqrt{a_s})$，故
$$
 \sum_{x,u',v'\in Q_{4s}}\mathcal E(x,u',v')
                  \lesssim \sqrt{e_j}\,s^9 a_D a_s .
$$
限制于 $x\in Q_s,u'=x+u,v'=x+v$，$u\in U_r,v\in U_s$。至少有 $c\,2^{-3m}s^9$ 个三元组。第一配对项至少 $c a_Da_s$。取 $\zeta_m=c_*2^{-6m}$ 且 $c_*$ 充分小，便有某个 $x$ 使至少一半 $v$ 各有至少四分之三的 $u$ 满足 $T^{y_0-x}_{uv}\ge c a_s$。这里先用 Markov 使坏三元组占比小于 $1/16$，再固定 $x$。注意 $y_0-x\in\mathcal Y$。

对这样的 $v$，在合格 $u$ 中再取达到 $p_i$ 的点集 $A$，有 $|A|\gtrsim r^3$。记 $T=T^{y_0-x}$。按[窗口二访 (3)](../switch/window.md)取权 $\mathbf1_A(u)/T_{0u}$，得
$$
 \left(\sum_{u\in A}T_{uv}\right)^2
  \le 4T_{0v}\sum_{w\in A}\frac{T_{wv}}{T_{0w}}\sum_{u\in A}T_{uw}
  \le C T_{0v}\frac{r^3}{p_i}\sum_{w\in A}T_{wv}.
$$
最后用 $T_{0w}\gtrsim p_i a_r$ 及复 Wick 上界给出的列和 $\lesssim X_r$。约去一个和，另一个和至少为 $c r^3 a_s$，得 $h_{y_0-x}(v)\gtrsim p_i$。再用 (3) 换远端，得到 (4)。全程小亏损只用在 $j$，无须检查 $i$ 或中间尺度。

## 累计例外长度

固定一个足够大的起始纪录 $i_0$。有无穷多个纪录，因为 $X_{2^j}\gtrsim 2^{3j/2}$ 在无穷多个指标上成立，见[严格端点 (1)](strictendpoint.md)，故 $j-d_j$ 无界。固定 $m$。从 $i_0$ 走到末纪录 $n$，若前方 $m$ 个指标中有纪录则走到其中最远者，否则跳至下一个纪录。任意相邻两步的总长度大于 $m$，故步数 $N\le 2n/m+2$。

长度大于 $m$ 的步中除终点外的内部指标全是非纪录，故这些步的长度和至多 $2d_n$。长度至多 $m$ 但 $e_j>\zeta_m$ 的步，由 (2) 及各终点互异，长度和至多 $m(j_{\zeta_m}+d_{n+1}/\lambda_{\zeta_m})$。记这两类步的总长度为 $L$，则
$$
                          L\le C_m(1+d_{n+1}).
$$
它们用 (3)，其余步用 (4)。取两式中乘法常数的共同下界 $0<c\le1/2$，与 $m$ 无关。加性误差累计至多 $2C b_D$，由起点和终点得
$$
                c_{i_0} c^N 2^{-L}\le C' b_D .                      \tag{5}
$$

另一方面，[荷二严格幂 (1)](chargedrop.md)给某个固定 $\tau>0$，使
$$
 b_D\le C D^{-1-\tau}/a_D\le C'2^{-\tau n+d_n}.
$$
这里的荷二输入只需要[早期计数 (3)](peakcount.md#使很远的峰不能单独遮住整段区间)背后的纪录降幅和 $K\le G^2$，不使用本页结论。代回 (5)，取以二为底的对数，
$$
      \tau n\le 2\log_2(1/c)\,n/m+C'_m(1+d_{n+1}).
$$
先固定 $m$ 足够大使首项至多 $\tau n/2$。此后 $C'_m$ 固定，故所有充分大纪录 $n$ 都有 $d_{n+1}\ge c' n$。又 $d_{n+1}-d_n\le C$，由 $X_{2^{n+1}}\ge X_{2^n}$ 及轴谱比较即知。

对任意大 $k$，取不超过 $k$ 的最后一个纪录 $n$。若 $n\ge k/2$，由不减性 $d_k\ge d_n\gtrsim k$。否则非纪录计数给 $d_k\ge k-n>k/2$。于是 $S_k\lesssim 2^{-\varepsilon k}$，由轴谱比较及向上取整得到 (1) 首式。其余两式用 $G(x)\lesssim X_{|x|}/|x|^3$ 和分壳求和，必要时减小 $\varepsilon$。

这证明的是从格距一量起的幂次增益。证明允许稀疏而很长的近平坦区间。它也没有排除普通二点像 $|x|^{-3/2}$ 乘发散缓变因子的情形，这正是从另一侧攻克全尺度平方泡图比较仍需处理的情况。
