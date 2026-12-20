# 非高斯性的荷二壳分数矩判据

**研究稿，待复核。** 取三维最近邻铁磁 XY 模型，单点 Haar 概率测度，零场，自由边界，在磁化率发散阈值 $\beta_\chi$ 先取全空间极限。用 $|x|=|x|_\infty$，令
$$
 \begin{gathered}
 G(x)=\langle z_0\bar z_x\rangle,\qquad K(x)=\langle z_0^2\bar z_x^2\rangle,
 \qquad z_x=e^{\mathrm i\theta_x},\qquad g(r)=G(re_1),\quad k(r)=K(re_1),\\
 X_R=\sum_{|x|\le R}G(x),\qquad a_R=X_R/R^3,\qquad
 A_i=2^{-3i/2}X_{2^i},\qquad w_i=2^{3i} k(2^i).
 \end{gathered}
$$

## 定理

固定 $1/2<\theta\le1$ 和 $\sigma>0$。若规范方差下磁场的每个子列极限四点都满足 Wick 分解，则沿任意趋于无穷且满足 $A_N\ge 2^{\sigma N}$ 的指标列，
$$
 \boxed{\displaystyle
             \frac1N\sum_{i=0}^N w_i^\theta\longrightarrow\infty .
 }                                                               \tag{1}
$$
因而只要在普通二点有上述增长的同一无穷列上，某个 $\theta>1/2$ 的平均有界，就有非高斯重构子列。这里 $N$ 是二进尺度的指标。由位置比较和轴向单调，改用每个倍壳上 $K$ 的总质量等价（求和指标允许向前平移固定步，起始项补常数）。特别，存在 $1/2<\theta<1$ 使 $\sum_{i\le N}w_i^\theta=O(N)$ 时，高斯假设迫使
$$
 X_R=R^{3/2+o(1)},\qquad g(R)=R^{-3/2+o(1)},\qquad k(R)=R^{-3+o(1)} .
$$

[纪录跳跃 (1)](recordjump.md)需控制 $\sum_{i\le N}w_i$。新判据允许极少数壳的质量使这一和远超 $N$。证明的要点是把普通二点两个纪录间的传递损失取对数，在一个宽度由前一纪录决定的细长盒上，先用四点行列式，再合并两条普通开迹。第一步付出的代价随中间距离增长，第二步代价随之下降。两者平衡后只剩小于 $\theta$ 的幂。短步才用高斯假设。

## 纪录和传递量

取 $0<\eta<1/2$ 使 $p=1/(1+2\eta)<\theta$，再固定 $0<\lambda<1$。记
$$
 \widehat A_i=\max_{0\le l\le i}2^{-\eta(i-l)} A_l,\quad
 V_i=\max_{0\le l\le i}2^{-\eta(i-l)}\sqrt{w_l},\quad
 W_i=\sum_{l\ge i}2^{-\lambda(l-i)} V_l^2 .
$$
称 $A_i=\widehat A_i$ 时 $i$ 为纪录。下文常数可依赖 $\eta,\lambda$ 和固定模型，不依赖尺度和间距。由[荷二增长判据](chargecriterion.md)，高斯假设推出 $\sum_{|x|\le R}K(x)=R^{o(1)}$，所以 $w_l\le C_\epsilon 2^{\epsilon l}$ 对每个 $\epsilon>0$ 成立，$W_i$ 有限。若 $i<j$ 为相邻纪录，则
$$
                V_l\le C2^{-\eta(l-i)}V_i\quad (i\le l<j).         \tag{2}
$$
这是[平滑荷比 (1)](chargeratio.md)的二进版，取 $\alpha=3/2+\eta$，在此区间 $\widehat A_l=2^{-\eta(l-i)} A_i$。此外一直有 $V_{l+1}\le2^{3/2}V_l$。

固定末纪录 $n$，$D=2^n$，取[四点行列式](conedrop.md)的同一组盒
$$
 \mathcal Y=[-102D,-98D]^3\cap\mathbb Z^3,\qquad
 S_r=\{u:r\le u_1<5r/4,\ \delta r\le u_2,u_3<2\delta r\},
$$
其中固定 $0<\delta<1/32$，若需要就将所引证明的锥缩窄。仅使用充分大的 $r$。令
$$
 D^y_{uv}=\frac{\langle z_0 z_u\bar z_y\bar z_v\rangle}{G(y)},\qquad
 h_y(u)=D^y_{0u}/G(u),\quad y\in\mathcal Y .
$$
记 $P_i$ 为 $S_{2^i}$ 上 $\min_{y\in\mathcal Y}h_y$ 的上中位数，即至少半数点达到的最大下界。设 $B_D=\sqrt{k(D/8)}/a_D$。引用[四点行列式 (2)、(4)–(7)](conedrop.md)，取纪录参数 $\rho=3/2-\eta$，有如下事实。

* 在纪录半径 $r$ 的任意固定比例距离上 $G\asymp a_r$，比较常数可依赖所取比例区间。对所有尺度有 $g(r)\le C a_r$ 和 $a_s\le C(r/s)a_r$（$s\ge r$）。
* $P_n\le C B_D$，每个固定的充分大纪录 $i$ 都有 $P_i\ge c_i>0$，与末纪录无关。
* 对任意两个这样的纪录 $i<j\le n$ 有 $P_j\ge c\,2^{-(j-i)}P_i$。在高斯假设下，任给固定 $M$，只要 $j-i\le M$，$i\ge i_0(M)$，还有
$$
                       P_j\ge c P_i-C B_D .                        \tag{3}
$$
此处的 $c,C$ 与 $M$ 无关。短步用到的相对 Wick 误差只涉及半径 $2^j$ 和 $D$，允许它们任意远离。

## 两个任意相邻纪录间的估计

以下证明对充分大相邻纪录 $i<j$，
$$
 \boxed{\quad P_j\ \ge\ P_i
       \exp\{-C(1+V_i^{2p}+\log(1+W_j))\} .\quad}                   \tag{4}
$$
记 $r=2^i,s=2^j,m=j-i$。令 $T\ge2$ 为整数，暂设 $T\le m/4$。在半径 $b=2^T r$ 取一组中间点
$$
            L=\{u:b\le u_1<5b/4,\quad
                             r/8\le u_2,u_3<r/4\}.
$$
它的两个横向宽度是 $r$ 量级，$|L|\ge cbr^2$。以下对每个远端 $y$ 分别作两次窗口估计，写 $D'=D^y$。

为明确所用的归一，设有限点集 $S$ 上 $D'_{0u}\ge H>0$，$\max_{w\in S}\sum_{u\in S}D'_{uw}\le J$。由[背景窗口二访 (3)](../switch/window.md)取权 $\mathbf1_S(u)/D'_{0u}$，有
$$
 \left(\sum_{u\in S}D'_{uv}\right)^2
 \le 4D'_{0v}\sum_{w\in S}\frac{D'_{wv}}{D'_{0w}}\sum_{u\in S}D'_{uw}
 \le \frac{4J D'_{0v}}H\sum_{w\in S} D'_{wv} .
$$
故
$$
                 D'_{0v}\ge\frac H{4J}\sum_{u\in S}D'_{uv}.        \tag{5}
$$
所有位置固定后先在有限自由盒用背景二访，再过自由极限，权也可取极限矩给出的确定权。

### 先移到细长盒，损失的对数至多为距离比

对 $u\in S_r$ 和 $v\in L$，由[差方向交换](dipole.md)、坐标单调及位置比较，
$$
 \begin{aligned}
 D'_{uv}&\ge G(v-u)-G(v)G(y-u)/G(y)\\
         &\ge g(v_1-r/2)-g(v_1)\ge c(r/b)g(v_1).
 \end{aligned}                                                     \tag{6}
$$
确实 $G(y-u)\le G(y)$，且 $|v-u|_1\le v_1-r/2$。末步由[单点预测 (6)](../continuity/prediction.md)和凸性得到 $g(t)-g(t+1)\ge c g(t)/t$ 后求和。这里不需要在半径 $b$ 上的任何纪录性质。又有
$$
                       g(v_1)\ge a_r\exp(-C 2^T).
$$
因为在 $r/2,r$ 上有 $g\asymp a_r$，从这两点的对数割线斜率向右用对数凸性即可。

在 (5) 以 $S_r$ 中达到中位数的点作 $S$。可取 $H=cP_i a_r$、$J=C X_r$，后者由 $D'_{uw}\le G(w-u)+G(w)$ 及求和得到。故 (6) 给出
$$
             D'_{0v}\ge P_i a_r\exp(-C 2^T)\qquad(v\in L).         \tag{7}
$$
沿用 $a_r$ 作单位，避免引入 $a_b/g(b)$ 的额外未知常数。

### 再从细长盒合并到下一纪录

对 $u\in L$、$v\in S_s$，应用[两条普通开迹合并](twotrail.md)，如[纪录跳跃 (7)–(8)](recordjump.md)，取连接指派 $0\to y,u\to v$。由于 $|v-u|\asymp s$，有
$$
 D'_{uv}\ge c a_s\exp(-C I),\qquad
 I=\sum_x p_{0y}(x)p_{uv}(x),\quad
 p_{ab}(x)=\frac{\langle z_x^2\bar z_a\bar z_b\rangle}{G(a-b)} .
$$
一访由[近腿估计 (1)](nearleg.md)控制，两个端对的距离分别与 $D,s$ 可比。将到两对各自最近端的距离与一取最大，再取以二为底的对数下整，所得指标分别记 $l,h$。于是
$$
 I\le C\sum_{\max(l,h)\ge i+T-C_0}
      2^{-3|l-h|/2} V_l V_h\min(1,2^{j-h}).
$$
这里体积至多 $C2^{3\min(l,h)}$，而两端对之间的最小距离至少为 $c b$。保留较大的指标 $d=\max(l,h)$。由于 $V_{\min(l,h)}\le 2^{\eta|l-h|} V_d$，将最后的截断换成 $\min(1,2^{j-d})$ 至多付 $2^{|l-h|}$。仍有 $2^{-(1/2-\eta)|l-h|}$ 可和，故
$$
               I\le C\sum_{d\ge i+T-C_0}V_d^2\min(1,2^{j-d}).       \tag{8}
$$
只取 $T>C_0+1$。对 $d<j$ 用 (2)，费用至多 $C2^{-2\eta T}V_i^2$。对 $j\le d\le j+\lfloor\eta m/2\rfloor$，由 (2) 末项和 $V_{l+1}\le 2^{3/2}V_l$，费用至多
$$
 C V_i^2 2^{-2\eta m}
                 \sum_{h=0}^{\lfloor\eta m/2\rfloor}2^{2h}
 \le C V_i^2 2^{-\eta m}\le C V_i^2 2^{-2\eta T}.
$$
余下部分至多 $C2^{-\kappa m}W_j$，其中 $\kappa=(1-\lambda)\eta/2>0$。

在 (5) 再取 $S=L$，用 (7) 的 $H$。对每个 $w\in L$，仍有 $D'_{uw}\le G(w-u)+G(w)$，可用 $J=C X_{4b}\le C2^{2T} X_r$。由 $|L|\ge cbr^2$ 和 $G(v)\le C a_s$，得到对所有 $v\in S_s$、$y\in\mathcal Y$ 一致的
$$
 h_y(v)\ge P_i\exp\{-C(2^T+2^{-2\eta T}V_i^2+2^{-\kappa m}W_j)\}.
                                                                    \tag{9}
$$

### 优化

取 $T=C_0+3+\lceil p\log_2(1+V_i^2)\rceil$（$C_0$ 取整数）。若 $m\ge4T$ 且 $m\ge\kappa^{-1}\log_2(1+W_j)$，则 (9) 的前两项代价之和至多 $C(1+V_i^{2p})$，尾项至多一。否则用 $P_j\ge c2^{-m}P_i$，其对数代价至多 $C(1+\log(1+V_i^2)+\log(1+W_j))$。两种情况均得 (4)。特别，若下一纪录之后的壳异常大，只须支付尾和的对数。


## 跨过全部长步

反设沿某列 $N\to\infty$ 有 $A_N\ge2^{\sigma N}$ 且
$\sum_{i=0}^N w_i^\theta\le C_*N$。固定 $0<\epsilon_0<\min(\sigma,1/2)$，取 $N'=\lfloor(1-\epsilon_0)N\rfloor$。由滑动红外界 $A_N\le C2^{(N-N')/2}A_{N'}$，在 $N'$ 以前（含 $N'$）取实现 $\widehat A_{N'}$ 的纪录 $n$，便有
$$
           A_n\ge c2^{\sigma N/2},\qquad n\le (1-\epsilon_0)N .
$$
因而 $n\to\infty$。又
$$
               \sum_{i=0}^n (V_i^{2\theta}+W_i^\theta)
                               \le C(C_*+1)N .                      \tag{10}
$$
事实上 $V_i^{2\theta}\le\sum_{l\le i}2^{-2\eta\theta(i-l)}w_l^\theta$。对 $W_i$ 用 $\theta\le1$ 的次可加性，$l\le N$ 部分再作一次几何求和。对 $l>N$ 用 $V_l^2\le C_\epsilon 2^{\epsilon l}$，取 $\epsilon<\lambda\epsilon_0/2$，由 $n$ 与 $N$ 的间隔知此尾部合计趋零。

固定任意大整数 $M$，从充分大的一个固定纪录 $i_*\ge i_0(M)$ 走到 $n$。每次若前方 $M$ 个指标内有不超过 $n$ 的纪录，就走到其中最远者，用 (3)。否则跳到下一纪录，用 (4)。连续两步总长大于 $M$，步数 $k_*\le 2N/M+2$。将每步乘法系数缩至不超过 $1/2$，各步的加法误差之和由几何级数控制为 $C B_D$。结合起点正下界和 $P_n\le C B_D$，
$$
 \log(1/B_D)\le C(M)+C k_*+
      C\sum_{i\to j\ {\rm 长步}}\big(V_i^{2p}+\log(1+W_j)\big).
$$
这里 $C(M)$ 只含固定起点等常数，$k_*$ 和求和前的 $C$ 与 $M$ 无关。长步的各起点互异，终点也互异。利用 $\log(1+t)\le C_p t^p$、Hölder 和 (10)，末和至多
$$
                        C(C_*) k_*^{1-p/\theta} N^{p/\theta}.
$$
另一方面 $B_D=2^{9/2}\sqrt{w_{n-3}}/A_n$，故
$\log(1/B_D)\ge(\sigma\log 2)N/2-O(\log N)$。先让 $N$ 沿所取序列趋于无穷，除以 $N$ 的不等式给
$$
              \tfrac12\sigma\log 2
                 \le C(C_*)\big(M^{-1}+M^{-(1-p/\theta)}\big).
$$
再令 $M\to\infty$ 即矛盾，证明 (1)。

若平均对全部 $N$ 有界，得到 $X_R\le R^{3/2+o(1)}$。由[临界反射 (2)](../os/reflection.md)的 $1\le C R g(R)\sum_{l\le R}l g(l)$ 推出 $g(R)\ge R^{-3/2-o(1)}$，位置比较给 $X_R$ 同阶的指数下界，再用[折叠荷二 (1)](foldcharge.md)。若 (1) 失败，则按[磁场重构](../os/field.md)和[四点判别](../os/gaussian.md)取得非高斯重构子列。临界性用于上述反射输入、滑动红外界、零磁化单点预测和磁场子列的矩紧性。这里仅把有条件的非高斯判据加强到分数矩，仍然允许普通二点的上增长指数恰为 $3/2$，也未排除荷二壳分数矩的平均以任意慢的速度趋于无穷。
