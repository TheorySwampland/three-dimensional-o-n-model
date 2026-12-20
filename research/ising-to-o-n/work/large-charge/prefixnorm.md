# 逐层删环的矩阵估计与标记前缀的指数收缩

**研究稿，待复核。** 三维最近邻铁磁 XY，零场，$\beta=\beta_\chi$。用点积二点函数 $G(x)=\langle z_0\bar z_x\rangle$，$z_x=e^{\mathrm i\theta_x}$，$g(n)=G(ne_1)$，$|x|=|x|_\infty$，$Q_r=\{|x|\le r\}$，
$$
 X_r=\sum_{Q_r}G,\qquad A_r=X_r/r^3 .
$$
采用[单荷开迹](../ising-i/trace.md)的有限测度 $\mu_{ab}$，总质量 $G(a-b)$，两份物理源为 $a-b,0$。合并后在配对方向有开迹 $\gamma:a\to b$ 和一批闭迹。端点算入访问集，同一点重访只算一次。

给定 $|a-b|=n$，经平移和格点旋转令 $a_1=\lfloor n/2\rfloor$，$b_1=a_1-n$。写 $L=\{x_1>0\}$。令 $D$ 为开迹和所有未在 $L$ 内有限闭合的轨道的顶点并。即一个点不在 $D$ 当且仅当通过它的每一段都能在某个有限 $E\subset L$ 内追踪成不含外端的闭迹。固定 $n$、全部候选点和 $E$ 先取自由盒穷竭，再取 $E\uparrow L$，详见[单侧壳的极限约定](../sector/annulus.md)。记 $D_1$ 为只看开迹的访问集。对 $D_1$ 的上界可理解成任意自由穷竭的上极限。

## 结论

固定 $\kappa>0$。存在 $d\ge128$、$c,\alpha>0$、$C<\infty$，只依赖模型与 $\kappa$。任取
$$
 n=r_0>r_1>\cdots>r_m\ge1,\qquad
 r_{i-1}\ge d r_i,\qquad g(6r_i)\ge \kappa A_{r_i}\quad(1\le i\le m).
$$
写 $V_r=\{w:r/4\le |w-a|\le4r\}$，$Y_j(F)=\sum_{i=1}^j |V_{r_i}\cap F|/X_{r_i}$。对每个前缀 $1\le j\le m$，
$$
 \boxed{\quad
 \mu_{ab}\{Y_j(D)\le\alpha j\}\le C A_n e^{-cj}.
 \quad}                                                        \tag{1}
$$
纯开迹有
$$
 \mu_{ab}\{Y_j(D_1)\le\alpha j/2\}
 \le C A_n\left(e^{-cj}+\frac{n^2 A_n^2}{j A_{r_1}}\right).
                                                                  \tag{2}
$$
特别若 $r_1\le (n A_n)^{-1/2}$，则 (2) 右端也可取 $C A_n e^{-cj}$，允许减小 $c$。

对充分小的固定 $\kappa$，每个充分大的 $n$ 均可在 (1) 中取 $m\gtrsim\log n$。若 $nA_n$ 趋零，则 (2) 的指数版本可取 $m\gtrsim\log(1/(n A_n))$。归一单位 $A_n$ 不要求与实际源质量可比。选择壳只需在壳本身有一次二点下界，完全不要求 $r^{3/2}g(r)$ 的绝对大小，也不用短距幂包络。

证明的主要改变是把[单侧壳](../sector/annulus.md)中的一次删环 Cauchy–Schwarz 改成逐层的矩阵估计。误差带有已经存活的长腿质量，因而可以在固定倍率下取得每层固定比例的收缩。

## 有限图上的逐层核

固定有限铁磁 XY 图，$Z_J(P)$ 为插入 $\exp(\mathrm i(P,\theta))$ 的未归一配分函数。以下把点名也用作单位整数电荷。先用 $G_{xy}=Z_J(x-y)/Z_J(0)$ 记该图的二点函数。

按由大到小的顺序，在每层选一批随机禁点。选择相互独立且独立于配对。开迹必须避开所有已选禁点。还可要求所有碰到禁点的闭迹都在同一个指定区域内，该要求只读已披露的闭迹。令 $C_k$ 表示前 $k$ 层的闭迹限制。

逐层披露碰到本层禁点、以前没有披露的闭迹，保留其在另一方向的取向。按[真空删环](../ising-i/trace.md)的 Beta 积分拆分配对权。每次在上次的余图上重复即可，未删的边和端头各半边乘上新因子，因子相乘。记累积因子为 $p_x\in[0,1]$，禁点处为零，累积余耦合为 $J^p_{xy}=p_xp_yJ_{xy}$，另一方向的累积背景为 $2q$。写
$$
 e=Z_{J^p}(q),\qquad H_{xy}=Z_{J^p}(q+x-y),\qquad
 U_{xy}=p_xp_yH_{xy},\qquad v_z=p_b H_{zb}.
$$
$\rho_k$ 包括最初的 $Z_J(0)^{-2}$、选点律、披露部分的权及 Beta 积分，不含余图积分。用 $\int_k$ 表示对 $\mathbf1_{C_k}d\rho_k$ 积分。前 $k$ 层的平均生存质量为
$$
 S_k(z)=\int_k p_z e v_z,\qquad S_k=S_k(a).
$$
确实，幸存开迹完全在余图，已披露闭迹的权与开迹端点无关。上式在每层局部判定中都成立。

固定旧披露，把下一步新选点及新披露的未归一积分记为 $\mathcal I$，此积分**不加新闭迹限制**，也不再除以任何配分函数。新量带撇。对 $F=H$ 或 $U$，
$$
 \mathcal I(e'^2)=e^2,\qquad
 \mathcal I(v_z'^2)\le v_z^2,\qquad
 \mathcal I(F_{xy}'{}^2)\le F_{xy}^2,\qquad
 \mathcal I(e' F'_{xy})\ge e F_{xy}-\sum_w h_w H_{xw}H_{wy},          \tag{3}
$$
其中 $h_w$ 为新层点 $w$ 的入选概率上界。前三式是余图上真空删环的范数公式，电荷分别取 $q,q+z-b,q+x-y$，新增的端头因子至多为一。最后一式对 $U$ 用[任意背景的一访](../switch/background.md)，物理源 $q+x-y,-q$。不加回避时质量为 $eH_{xy}$，访问一点 $w$ 的质量为 $H_{xw}H_{wy}$，乘旧端头因子后作并集界即得。对 $H$，只需将新端头因子放大到一。若 $e=0$，末式由非负性成立。此处保留所有 $e=0$ 的披露。

取任意有限点对概率权 $\lambda_{xy}$ 与正常数 $D_{xy}\ge G_{xy}$。用 $\|\cdot\|_\lambda$ 表示 $\ell^2(\lambda)$ 范数。定义
$$
 P_k(F;\lambda,z,D)=
 \int_k v_z\left\|\frac{F_{xy}-G_{xy}e}{D_{xy}}\right\|_\lambda .
$$
原则上单点对的控制不足以在新一层封闭。下面的估计同时处理一行、一列及两指标都变化的矩阵，
$$
 \begin{aligned}
 P_{k+1}(F;\lambda,z,D)
 &\le 4P_k(F;\lambda,z,D)\\
 &\quad+2\int_k v_z
 \left(\sum_{xy}\lambda_{xy}\frac{\sum_w h_w H_{xw}H_{wy}}{D_{xy}}\right)^{1/2}.
 \end{aligned}                                                     \tag{4}
$$

证明固定旧披露，记 $L_{xy}=\sum_w h_w H_{xw}H_{wy}$。对 $F_{xy}>2D_{xy}e$ 的旧坏对，(3) 与三角不等式给
$$
 \big[\mathcal I((F'_{xy}-G_{xy}e')^2)\big]^{1/2}
 \le F_{xy}+G_{xy}e\le 3|F_{xy}-G_{xy}e|.
$$
旧好对且 $e>0$ 时，以 $F_{xy}e'/e$ 为中间项，由 (3)
$$
 \mathcal I((F'_{xy}-F_{xy}e'/e)^2)
 \le 2(F_{xy}/e)L_{xy}\le4D_{xy}L_{xy}.
$$
另一个差的二范数等于 $|F_{xy}-G_{xy}e|$。若旧好对且 $e=0$，则 $F_{xy}=0$，(3) 给出左边新偏差为零。除以 $D_{xy}$ 后在点对上取二范数，仍是同样两项之和。对新长腿作条件 Cauchy–Schwarz，$\mathcal I(v_z'^2)^{1/2}\le v_z$。新限制可直接丢去，旧限制完整保留。积分即得 (4)。

## 随机环与端点平移

对每个半径 $R$ 独立掷一次公平硬币，一面整层不选点，另一面独立均匀选整数
$$
 u\in[\lceil R/4\rceil,\lceil R/2\rceil],\qquad v\in[3R,4R].
$$
在 $u\le |w-a|\le v$ 上每点独立投放均值 $1/X_R$ 的 Poisson 标记，正数即为禁点。故 $h_w\le\mathbf1_{V_R}(w)/X_R$，并有 $S_{k+1}\ge S_k/2$。取一个所有层共用的均匀整数 $t\in[n/10,n/5]$，要求已披露闭迹完全在 $L_t=\{x_1>t\}$ 内。先以 $L_t\cap E$ 代替 $L_t$，$E$ 足够大，再取文首的两步极限。$t$ 的平均并入 $\int_k$。

置 $B=A_n$，$s_k=S_k+B2^{-k}$，于是 $s_l\le 2^{k-l}s_k$ 当 $l\le k$。在两步极限后，对 $r=r_{k+1}$ 及 $|z-a|\le4r$ 有
$$
 |S_k(z)-S_k|\le C B\sqrt{r/n}
       + C\sum_{i=1}^k (r/r_i) S_{i-1}
 \le C d^{-1/2} s_k .                                               \tag{5}
$$
确实将全部数据平移 $a-z$。在平移后的禁点和半空间上，先把远端 $b+a-z$ 换回 $b$。由[反射差估计 (4)](../sector/annulus.md)，损失至多 $CB\sqrt{r/n}$。这里使用 $x_1=0$ 反射，平移后半空间仍在该面正侧，进一步的闭迹限制只会减小两个平方范数。远端与其镜像的三个二点读数由轴向夹逼落在 $g(2|b_1|\pm C r)$ 之间，轴向凸性和 $g(\lfloor n/2\rfloor)\le CB$ 给所需差分。$t$ 的平移以总变差付 $CB r/n$。

现在两个端点已复原。平移后的第 $i$ 个环夹在原心的两环之间，内外半径分别朝内外放宽或收紧 $|z-a|$。允许区域有余量，所有这些环仍在 $L_t$ 内。用同一 Poisson 场作单调夹逼。修改后每对半径的分布与原分布总变差至多 $C r/r_i$。从最内层起依次换回原分布，修改第 $i$ 层时外面 $i-1$ 层均未改变，故代价至多 $C(r/r_i) S_{i-1}$，可直接丢掉后续限制。求和得 (5)。最后用 $r/r_i\le d^{-(k+1-i)}$ 和 $B\le2^k s_k$。

以下 (5) 用于固定 $n$ 的有限图上，右端常数可加倍。因为有限多个 $S_k(z)$ 有上述两步极限且 $s_k\ge B2^{-k}>0$，先选充分大的共同 $E$，再选充分大的自由盒，即同时得到这个版本。有限图二点上界可用自由极限，下界在指定的有限位置上可损失因子二。所有有限图估计结束后才取两步极限，不需要披露参数本身收敛。

## 矩阵估计的封闭

对任一后续半径 $r=r_i$、$i>k$，在 $a+Q_{4r}$ 内任取 $z$ 及点对概率权 $\lambda$，分母用
$$
 D^r_{xy}=G_{xy}+A_r .
$$
记 $P_k(r)$ 为相应 $P_k$ 对两种 $F$、$z,\lambda$ 的上确界。$P_0(r)=0$。对 $R=r_{k+1}$、$r=r_i$、$i>k+1$，有
$$
 P_{k+1}(r)\le4P_k(r)+C\sqrt{A_R/A_r}\,[s_k+P_k(R)] .                \tag{6}
$$
为证此式，先有
$$
 \int_k e v_z\le S_k(z)+\int_k (1-p_z^2)e v_z
 \le S_k(z)+(1+A_R)P_k(R)\le C(s_k+P_k(R)).
$$
这里用了 $U_{zz}=p_z^2 e$ 以及 (5)。看 (4) 的根号，令 $\nu$ 为 $V_R$ 上的均匀概率，$\lambda_1,\lambda_2$ 为两边缘。由 $D^r\ge A_r$、$|V_R|/X_R\le C/A_R$ 和 Cauchy–Schwarz，该根号至多
$$
 \frac{C}{\sqrt{A_r A_R}}
 \left(\|H_{xw}\|_{\lambda_1\otimes\nu}
       +\|H_{wy}\|_{\nu\otimes\lambda_2}\right).
$$
这里 $x,y$ 在小球，$w\in V_R$，两段距离均在 $[R/8,5R]$，由[位置比较](../infrared/scale.md)有 $D^R_{xw},D^R_{wy}\le C A_R$。两组新概率矩阵都在 $P_k(R)$ 所容许的范围内。各范数乘 $v_z$ 积分至多 $C A_R(P_k(R)+\int_k e v_z)$，证得 (6)。

[滑动估计](../infrared/scale.md)给 $A_R/A_r\le C r/R$。将 (6) 对此前每一层展开，归纳得
$$
 P_k(r_{k+1})\le C_0 d^{-1/2}s_k .                                   \tag{7}
$$
具体地归纳假设只取 $P_l(r_{l+1})\le s_l$ 对 $l<k$ 成立，则
$$
 P_k(r_{k+1})
 \le C \sum_{l=0}^{k-1}4^{k-1-l}d^{-(k-l)/2} s_l
 \le C_0 d^{-1/2}s_k
$$
只要 $\sqrt d\ge16$。把 $d$ 增大使 $C_0 d^{-1/2}\le1$ 即可闭合。这里取矩阵范数后才对旧披露积分，避免了对旧生存质量再开平方。

## 以修剪后的实际访问数收缩

令 $r=r_{k+1}$，$M_r=\{y:r\le |y-a|\le2r\}$，故 $G_{ay}\asymp_\kappa A_r$。沿用[修剪二访](twinrate.md)的思路，但直接计入实际访问。对旧披露称 $y$ 合格，若 $e>0$ 且 $H_{ay}\le2G_{ay}e$。记 $I_y$ 为开迹访问 $y$ 且 $y$ 合格的指标，$\mathcal M_k$ 为带旧披露、开迹回避和闭迹限制的旧源测度，质量 $S_k$。令 $\delta=C d^{-1/2}$，以下常数允许依赖 $\kappa$。

在余图用背景一访，未修剪的质量为 $\int_k p_a H_{ay}v_y$，下界为 $\int_k U_{ay} v_y$。不合格部分由 $H_{ay}\le 2|H_{ay}-G_{ay}e|$ 控制，$e=0$ 时源质量也为零。由 (5)、(7) 得
$$
 \mathcal M_k(I_y)\ge G_{ay} S_k(y)-C A_r\delta s_k
 \ge G_{ay} S_k-C A_r\delta s_k .
$$
上界由 $\int_k H_{ay} v_y\le C A_r s_k$ 得到。不同点 $y,w$ 的[背景二访 (1)](../switch/background.md)第一顺序至多
$$
 2\int_{k,\ y,w\ {\rm 合格}}\! p_a\frac{H_{ay}}e H_{yw}v_w
 \le 4G_{ay}\int_k H_{yw}v_w
 \le C A_r (G_{yw}+A_r)s_k .
$$
另一顺序同理。同点直接用单访。此处只在 $e>0$ 的披露上除法。以上一访与二访针对同一个有披露的源测度，因为删环后配对的余图正是背景开迹，实际访问并不查看删去的闭迹。

于是 $N=X_r^{-1}\sum_{M_r} I_y$ 满足
$$
 \mathcal M_k(N)\ge c_1 S_k-C\delta s_k,\qquad
 \mathcal M_k(N^2)\le C s_k ,
$$
其中用到 $\sum_{w\in M_r}G_{yw}\le X_{4r}\le C X_r$。若 $S_k\ge B2^{-k}$，取 $d$ 足够大便有 $\mathcal M_k(N)\ge c_1 S_k/2$。在新环硬币开启时，每个 $M_r$ 内点均受标记，故损失至少为 $\frac12\mathcal M_k(1-e^{-N})$。由 $u^2/(1-e^{-u})\le C(u+u^2)$ 和 Cauchy–Schwarz，损失至少是 $c_2 S_k$。其余情形直接用 $S_{k+1}\le S_k$。合并得到
$$
 S_{k+1}\le(1-c_2)S_k+C B2^{-k},\qquad S_j\le C B e^{-c_3 j}.
$$
这些只含生存质量的估计按前述顺序取极限。

在极限的配对上令 $D_t$ 由 $L_t$ 定义，如同 $D$ 由 $L$ 定义。给定配对和 $t$，前缀保留概率至少 $e^{-Y_j(D_t)}$。故 $\mu_{ab}\{Y_j(D_t)\le\alpha j\}$ 对 $t$ 的平均至多 $CB e^{-c_3 j/2}$，取 $\alpha=c_3/2$。为了直接得到 (1)，可将共同的截断 $t$ 改为 $[-n/5,-n/10]$ 中的整数。此时所有 $D_t\subset D$。在 (5) 中改用镜面 $x_1=-\lfloor n/4\rfloor$，平移后允许区域仍严格留在镜面正侧，两端到镜面的距离仍均与 $n$ 可比，推导完全相同。这便证明 (1)。

## 删除额外闭迹与选择半径

在足够大的有限盒及 $E$ 上，若 $w\in V_{r_i}$ 是额外坏点，则某条闭迹同时经过 $w$ 与 $a+Q_{\lfloor n/8\rfloor}$ 的内边界上一点 $z$。由[定向闭迹估计 (3)](sparseprefix.md)及 Wick 上界，
$$
 \mu_{ab}\{\text{有闭迹经过 }w,z\}
 \le 3G_{wz}(G_{ab}G_{wz}+G_{az}G_{wb})\le C B^3 .
$$
总计 $O(n^2)$ 个 $z$。故额外分值的积分至多
$$
 C B^3 n^2\sum_{i\le j} A_{r_i}^{-1}
 \le C B^3 n^2/A_{r_1}.
$$
在有限盒中把低分事件按额外分值是否超过 $\alpha j/2$ 拆开，再取两步极限，即得 (2)。[临界下界](../infrared/scale.md)给 $A_r\gtrsim r^{-2}$，故当 $r_1\le(nB)^{-1/2}$ 时 $n^2 B^2/A_{r_1}\le C r_1^{-2}$，且 $r_1\ge d^{j-1}$。

最后说明可选壳数。对 $T$ 足够大，取 $2^i\le T$ 中 $X_{2^i}/2^{i/2}$ 的向上纪录。由 $X_R\gtrsim R$ 和统一倍增，至少有 $c\log T$ 个严格纪录。若 $s$ 是这样的纪录，则 $X_s-X_{s/2}\ge (1-2^{-1/2})X_s$，故 $g(s/2)\gtrsim A_s$。取 $r=\lfloor s/12\rfloor$，忽略有限小尺度，有 $g(6r)\gtrsim A_s\gtrsim A_r$。先固定由此得到的 $\kappa$，再按 $d$ 稀疏化只损失固定比例。对 (1) 取 $T=\lfloor n/d\rfloor$，对 (2) 的指数版本再与 $\lfloor(n A_n)^{-1/2}\rfloor$ 取小。临界性在这里通过 $X_R\gtrsim R$ 保障好壳数，在 (6)–(7) 则使用仅在无序侧直到临界点获得的滑动估计。上述收缩本身尚未给出全尺度平方泡图比较。
