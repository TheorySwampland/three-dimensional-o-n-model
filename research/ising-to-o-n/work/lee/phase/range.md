# 两块分解中的开路访问与逆温度导数

取有限铁磁图，边强度 $\beta J_{ij}$，单位球面零场 $O(N)$，$N\ge3$。记 $C_{ij}=s_i\cdot s_j$，$G_{xy}=\langle C_{xy}\rangle$，取 $G_{xy}>0$ 的不同两点。写
$$
 a=(N-2)/2,\qquad
 s_i=(X_i,Y_i),\quad X_i\in\mathbb R^{N-2},\quad Y_i\in\mathbb R^2,\quad
 r_i=|X_i|^2,\quad v_i=1-r_i .
$$
以下用 $Y$ 块的总径向导数与一条开路经过的不同点数表示温度导数。开路可以自行交叉。推导中温度不必接近临界。

## 振幅和开路

记 $Z_k(t)$ 为方向维数 $k$ 的零场配分函数，边强度 $\beta J_{ij}\sqrt{t_i t_j}$。$r$ 的律 $\mu$ 相对于独立 $\operatorname{Beta}(a,1)$ 乘积有密度正比于 $Z_{N-2}(r)Z_2(1-r)$。令
$$
 F_{xy}(r)=\langle X_x\cdot X_y\mid r\rangle,
 \qquad d\mu_{xy}=\frac{F_{xy}(r)}{\mu(F_{xy})}d\mu .
$$
给定振幅后，两个方向模型独立，第一块点积非负，由球面矩展开即得。归一化常数是 $(N-2)G_{xy}/N$。

在[球面偶矩配对](../../os/vector/cluster.md#振幅单调差与正链权)中加入 $C_{xy}$ 两标记，按非负权归一化，记连接两标记的开路为 $\gamma$。包含端点计
$$
 b_i=\Pr_{xy}(i\in\gamma).
$$
则
$$
 \boxed{\quad
 b_i=\frac{N\langle C_{xi} C_{iy}\rangle/G_{xy}-1}{N-1},\qquad
 (\mu_{xy})_i=(1-b_i)\operatorname{Beta}(a,1)
                  +b_i\operatorname{Beta}(a+1,1).
 \quad}                                                             \tag{1}
$$

证明在固定点 $i$ 暂不积分，将 $s_i$ 固定为任意单位向量，其余点先展开、配对。对 $i\notin\{x,y\}$，两标记要么互相连通而不经过 $i$，要么都接到 $i$。其余从 $i$ 回到 $i$ 的段各给一。第一类下 $C_{xy}$ 的颜色求和给 $N$，而改成 $C_{xi}C_{iy}$ 给一。第二类两者都给一。重新积分 $s_i$ 等价于恢复其局部配对，第二类正好是开路访问 $i$ 的事件。由此得第一个等式。把标记颜色限制于第一块时，第一类颜色权变成 $N-2$，第二类变成 $r_i$。后者的均值为 $(N-2)/N$，故两类比例不变，但第二类的 $r_i$ 律由原来的 Beta 律按 $r_i$ 增权。端点处 $b_i=1$，固定端点方向后另一个点均值由对称性平行于该方向，故同样成立。特别地
$$
 (\mu_{xy}-\mu)(r_i)=\frac{b_i}{(a+1)(a+2)}.                        \tag{2}
$$

## 径向得分

记
$$
 V_i(v)=\partial_{v_i}\log Z_2(v),\qquad S(v)=\sum_i V_i(v).
$$
$Z_2$ 的指数展开为关于 $v$ 的整幂级数且实非负参数时至少为一，因为每点出现偶数条腿，故导数延拓到闭立方。令角括号内的 $V_i,S$ 均按 $v=1-r$ 读取。则
$$
 \boxed{\quad
 \beta\partial_\beta\log(\beta G_{xy})
 =\mathbb E_{xy}|\operatorname{Range}\gamma|
           -\left[\mu(S)-\mu_{xy}(S)\right].
 \quad}                                                             \tag{3}
$$
更细地，只把与 $i$ 相邻的边乘共同参数 $p_i$，在 $p_i=1$ 读取
$$
 \tfrac12\partial_{p_i}\log G_{xy}
 +\tfrac12\mathbf1_{\{i=x\ \mathrm{或}\ i=y\}}
 = b_i+\mu_{xy}(V_i)-\mu(V_i).                                       \tag{4}
$$

证明将第一块平方半径换成 $u_i=p_i^2 r_i$，其它点不变。$Y$ 块在该点的参数变成 $p_i^2-u_i$。先验 $a r_i^{a-1}dr_i$ 变为 $p_i^{-2a}a u_i^{a-1}du_i$，$0\le u_i\le p_i^2$。考虑插入 $X_x\cdot X_y$ 的归一化积分，并在 $i$ 是端点时额外乘 $p_i$。这样分子首块的插入与配分合起来只用 $u_i$，不再显含 $p_i$。分子分母的 $p_i^{-2a}$ 消去，给两者对 $p_i^2$ 求对数导数。积分内部给 $\mu_{xy}(V_i)-\mu(V_i)$，上端点给两种边缘密度在一处的差，由 (1) 正好为 $b_i$。有限图积分的端点密度连续至一，内部求导由紧区间中可积的 $u_i^{a-1}$ 控制。因此 (4) 成立。对 $i$ 相加，每条边出现两次，得 (3)。

另可核对 $\mu(V_i)=\frac\beta2\sum_j J_{ij}G_{ij}$。对角模型求导后这是 $\frac\beta2\sum_j J_{ij}\langle Y_i\cdot Y_j/v_i\rangle$，给定 $s_i$ 时 $s_j$ 的条件均值等于 $G_{ij}s_i$。除数在零点的可积性来自 $v_i$ 密度在零附近有界和 $|Y_i|=\sqrt{v_i}$。

## 按访问位置计算的响应

当 $N=3,4$，$\mu_{xy}$ 在各 $r_i$ 的通常序下随机支配 $\mu$。事实上由[两块分解](../../os/vector/cluster.md#振幅单调差与正链权)，$\mu$ 满足格条件，而 $F_{xy}$ 随每个 $r_i$ 递增。取任意有序耦合 $r^1\ge r^0$，边缘分别为 $\mu_{xy},\mu$。亦可直接按固定次序依次取相同均匀分位数构造，因为格条件给定前面坐标时的单调回归，增权函数又递增。在零测边界按连续逼近即可。令
$$
 v^t=1-r^0-t(r^1-r^0),\qquad
 K_i(v)=\partial_{v_i}\sum_j\partial_{v_j}\log Z_2(v),
 \qquad c_a=(a+1)(a+2).
$$
从耦合、均匀的 $t\in[0,1]$ 和点 $i$ 的计数测度出发，按 $r^1_i-r^0_i$ 重加权并归一化，记作 $\mathbb Q$。由 (2)，点 $i$ 的边缘正好是 $b_i/\sum_j b_j$。则 (3) 变成
$$
 \boxed{\qquad
 \beta\partial_\beta\log(\beta G_{xy})=
 \mathbb E_{xy}|\operatorname{Range}\gamma|
 \left(1-\frac{\mathbb E_{\mathbb Q} K_i(v^t)}{c_a}\right).
 \qquad}                                                            \tag{5}
$$
这由线段上的微积分基本定理直接得到。不仅指标分布已知，给定指标 $i$ 时，单个 $v_i^t$ 在 $(0,1)$ 上有密度
$$
                         c_a u(1-u)^a .
$$
确实，对任意有界 $f$，
$$
 \mathbb E\left[(r^1_i-r^0_i)\int_0^1 f(v_i^t)dt\right]
 =\mathbb E\int_{r^0_i}^{r^1_i} f(1-s)ds
 = b_i\int_0^1 f(1-s)s^a(1-s)ds .
$$
最后一步由 (1) 计算两个分布函数的差。没有关于其余各点条件独立的假设。$K_i$ 描述在给定振幅的二维方向模型中，把所有平方半径共同平移时，第 $i$ 处局部径向导数的变化。

设 $v_i>0$。在给定振幅的 XY 展开中，$k_i$ 记 $i$ 点的半度数，每条边副本在两端各算一个度。由配分对 $v_i$ 的非负幂级数，有
$$
 K_i(v)=\sum_j\frac{\operatorname{Cov}_v(k_i,k_j)}{v_i v_j}
                -\frac{\mathbb E_v k_i}{v_i^2}.                        \tag{6}
$$
对 $j\ne i$ 的项非负，来自振幅格条件的混合对数导数。保留对角项相减至关重要。例如在齐次周期图 $v_j=w$ 时，设 $e_2(t)$ 为标准 XY 在参数 $t$ 时每点的耦合能量期望 $|V|^{-1}\mathbb E\sum_{ij\in E}J_{ij}\xi_i\cdot\xi_j$，则
$$
                   K_i(w\mathbf1)=\beta^2 e_2'(\beta w).
$$
此处要求边权图在点上传递。给 $v$ 加同一个常数即改变这个 XY 模型的整体逆温度。

## 周期盒的开路密度

在三维偶周期立方体 $\Lambda$ 上置 $V=|\Lambda|$，
$$
 M=V^{-1}\sum_x s_x,\qquad
 U_\Lambda=\mathbb E|M|^2 .
$$
先按 $G_{xy}/(V^2 U_\Lambda)$ 抽有序端点 $x,y$，再抽相应开路。这里允许 $x=y$，此时仍作两条标记腿的配对，可能访问其它点。(1)–(3) 对 $x=y$ 也成立，(4) 中端点项按重数计。确实在非端点 $i$ 拆开配对时仍只有原来的两种连接可能，在端点 $i=x=y$ 时标记变为 $|X_i|^2$，恰给第二种 Beta 律。现在 $\mu_{xy}$ 和 $b_i$ 都按上述权混合，分别记作 $\widehat\mu$、$\widehat b_i$。等价地，$\widehat\mu$ 的增权函数是给定振幅后第一块平均自旋的模平方的条件期望。于是
$$
 \widehat b_i=
 \frac{N\mathbb E[(M\cdot s_i)^2]/U_\Lambda-1}{N-1},\qquad
 \widehat b_i=\frac1V\mathbb E|\operatorname{Range}\gamma|.           \tag{7}
$$
对每个固定有序温度 $m=m_*(\beta)>0$，有
$$
 \boxed{\quad
 U_\Lambda\to m^2,\qquad
 \widehat b_i\to a_2(\beta)\ge m^4,\qquad
 V^{-1}[\mu(S)-\widehat\mu(S)]\to a_2(\beta).
 \quad}                                                             \tag{8}
$$
$a_2(\beta)$ 是沿磁化轴的归一化二次球谐均值。特别地，$N=3,4$ 时按 $\widehat\mu$ 作 (5) 的耦合，必有
$$
               \mathbb E_{\mathbb Q}K_i(v^t)\longrightarrow c_a .
$$
所以在所有有序点把这一平均量严格压低到与 $c_a$ 隔开一个常数，不可能成立。

为证 (8)，令 $M_l$ 表示以 $i$ 为中心边长 $l$ 的立方平均。周期高斯支配给 $\mathbb E|M_l-M|^2\le C_\beta/l$，可对零和的两组平均权之差用逆格 Laplace 能量，或用[周期磁化率端点](../../continuity/endpoint.md)中的同一估计。固定 $l$ 送环面趋大，再送 $l\to\infty$。由[周期态的分类](../../continuity/sphere.md)及均值遍历定理，任一遍历分量中 $M_l$ 趋于某个 $m e$，$|e|=1$。因此 (7) 中的比值趋于 $\nu_e((e\cdot s_i)^2)$，其中 $\nu_e$ 是对应遍历态。代入得 $a_2$，[单点球谐正性](../../embedding/charge-axis.md)给所列下界。

最后，$\beta\partial_\beta\log(\beta U_\Lambda)/V\to0$。事实上 $\partial_\beta U_\Lambda/V$ 是 $|M|^2$ 和每点键能的协方差。每点键能在概率中趋于压强导数，由零场压强可微性对两个固定小温差分别用指数 Markov 上界即得。其有界性给协方差趋零。用 (3) 的混合版本即证 (8) 末式。

## 去掉全部单点项

在同一环面另取相同两端 $x=y$，$x$ 均匀。此时振幅律为
$$
 d\mu_\circ=L_\circ\,d\mu,\qquad
 L_\circ=\frac{a+1}{aV}\sum_i r_i .
$$
其每点访问概率由 (1) 计算。令 $Q=V^{-1}\sum_x s_xs_x^{\mathsf T}$，则
$$
 b_\circ=\frac{N\mathbb E\operatorname{tr}Q^2-1}{N-1},\qquad
 \mu(S)-\mu_\circ(S)=V b_\circ-1 .                                  \tag{9}
$$
第一式来自平均 $C_{xi}^2$，第二式是 (3) 对 $G_{xx}=1$ 的应用。$V b_\circ\ge1$，因为标记点一定被访问。记 $\widehat b$ 为 (7) 的公共点值，以
$$
 \widehat L=\frac{d\widehat\mu}{d\mu},\qquad
 c=\widehat b/b_\circ,\qquad
 R=\widehat L-1-c(L_\circ-1)
$$
表示两个密度作线性消元的结果。则
$$
 \mathbb E_\mu[R\mid r_i]=0\quad\text{对每个 }i,\qquad
 \boxed{\quad \beta\partial_\beta\log U_\Lambda
            =c-1+\mathbb E_\mu[R S] .\quad}                           \tag{10}
$$
条件期望由 (1) 的仿射密度比精确消去。导数式将 (9) 代回 (3) 的混合版本即得。故最后一项可以把 $S$ 换成减去任意可积单点项之和后的余项。这一消元不要求逐点高阶协方差的符号。

在有序相，
$$
 b_\circ\to a_2(\beta)^2,\qquad c-1\to a_2(\beta)^{-1}-1>0 .           \tag{11}
$$
为证第一式，在无限周期极限的一个遍历分量中，空间平均 $Q$ 趋于 $Q_e=\frac{1-a_2}{N}I+a_2 ee^{\mathsf T}$。有限环面的全盒平均也有相应结论。确实，先对固定的局部盒平均 $Q_l$ 取极限，再令 $l$ 增大。对全盒的 $Q$，凸性给
$\mathbb E\operatorname{tr}Q^2\le\mathbb E\operatorname{tr}Q_l^2$。
反向将全盒磁化 $M$ 和局部 $Q_l$ 一同考虑。(8) 证明中的高斯支配使 $M$ 可以在均方误差 $O(1/l)$ 下换成同盒的 $M_l$。故
$$
 \lim_{l\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^3}
 \mathbb E\left\|Q_l-\frac{1-a_2}{N}I-\frac{a_2}{m^2}MM^{\mathsf T}\right\|_{\rm HS}^2=0 .
$$
对 $Q_l$ 平移平均并用 Jensen，等式对 $Q$ 也成立。$|M|\to m$ 依概率由相同的局部平均比较得到，代入 (9) 即证。最后 $0<a_2<1$，上界严格因非零温度的单点条件分布有全支撑。

若出现 $m_*(a_0)>0=m_*(b_0)$，$0<a_0<b_0$，则
$$
 \lim_{\Lambda\uparrow\mathbb Z^3}
 \int_{a_0}^{b_0}\mathbb E_\mu[R S]\frac{d\beta}\beta=-\infty .         \tag{12}
$$
事实上 $U_\Lambda(b_0)\to0$ 由小盒平均的凸性和零磁化遍历性即可。积分 (10) 的左边趋于负无穷，而 $c\ge0$。因此要排除重入，只须对 (12) 的左侧给出下界，无需在各温度逐项证明正性。虽然 $R$ 对每个点的任意函数都正交，尚未控制它与 $S$ 中多点部分的相关性。

## 逐点的阈值上界必然失败

仍在三维最近邻偶周期立方体取 $J_{ij}=1$，$N=3,4$。下面证明 (5) 不能靠对所有振幅逐点估计来满足。固定有序温度且
$$
                      \tfrac32\beta^2<c_a=(a+1)(a+2).
$$
则存在 $\delta=\delta(\beta,N)>0$，对所有充分大的环面有
$$
 \boxed{\qquad
 \max_{v\in[0,1]^V}\max_i K_i(v)\ \ge\ c_a+\delta .
 \qquad}                                                            \tag{13}
$$
这里 $K_i$ 完全是二维方向模型的有限图量。条件中的有序区间非空。事实上周期红外上界给 $m_*^2\ge1-Ng_3/\beta$，其中
$$
 g_3=\int_{[-\pi,\pi]^3}\frac{1}{4\sum_j\sin^2(k_j/2)}\frac{d^3 k}{(2\pi)^3}
 \le\frac\pi4\left(\frac3{4\pi}\right)^{1/3}<\frac12.
$$
用 $4\sum_j\sin^2(k_j/2)\ge4|k|^2/\pi^2$ 后，将积分区域换成同体积球只会增大径向递减函数的积分。红外上界由[周期高斯支配](../../continuity/endpoint.md)对每个非零频率取二阶导数并求和，再用 (8) 的盒平均极限。故对 $N=3,4$ 都可取 $Ng_3<\beta<N/2$，此区间满足所列严格不等式。

**局部削弱。** 写 $L=\log Z_2$，$H_{ij}=\partial_{v_i}\partial_{v_j}L$，$D_i$ 为 $i$ 及其六个邻居。先假定环面上 $\sup_{v,j}K_j(v)\le c_a+1$，否则无须再证。存在不依赖环面的常数 $C$，使
$$
                     \max_{j\in D_i}v_j\le\epsilon
 \quad\Longrightarrow\quad K_i(v)\le \tfrac32\beta^2+C\epsilon.       \tag{14}
$$
先说明对角项有一致界。固定 $i$ 以外的角，在该点积分得到 $I_0(\sqrt{v_i}|B|)$，$|B|\le6\beta$。此函数相对于 $v_i$ 的前两阶导数均一致有界，且本身至少为一。因此 $|H_{ii}|\le C_\beta$，而邻点振幅均平方不超过 $\epsilon$ 时，$|B|^2\le36\beta^2\epsilon$，同一计算给 $|H_{ii}|\le C_\beta\epsilon^2$。

对 $j\ne i$，$Z_2^2 H_{ij}$ 是关于 $v$ 的非负系数幂级数。确实按边强度对 $L$ 作链式求导时，仅出现一阶边期望和二阶边协方差，分别乘边强度的一阶或混合导数。前者乘 $Z_2$ 有非负系数展开，后者乘 $Z_2^2$ 则由[双角平方](../../os/cluster.md)逐项非负。链式求导的系数在 $\sqrt{v_i}$ 变量中只是正的 Laurent 单项式。另一方面 $Z_2\partial_{ij} Z_2-\partial_i Z_2\partial_j Z_2$ 是 $v$ 的通常整幂级数，故没有负次和半整数次项。

令 $v^0,v^1$ 只把 $D_i$ 的坐标分别全换成零或一。在 $v^0$ 处
$$
 H_{ij}(v^0)=\mathbf1_{j\sim i}\,\beta^2/4\quad(j\ne i).
$$
这是因为含 $v_i$ 的单项式至少含一个邻点半径，要在只对 $i,j$ 各微分一次后留下非零值，必须由同一邻边的两份副本给出。两份的系数由圆周二阶矩得到，余下的因子恰为删去这颗星后未动部分的配分。于是对 (14) 左侧的 $v$，
$$
 H_{ij}(v)\le H_{ij}(v^0)+C_\beta\epsilon H_{ij}(v^1),\qquad j\ne i.
$$
这里先比较乘回 $Z_2^2$ 后的系数，将涉及 $D_i$ 的正次项提取一个 $\epsilon$。再用 $Z_2(v^0)\le Z_2(v)$ 以及 $Z_2(v^1)/Z_2(v)\le e^{42\beta}$，后者只变动至多四十二条边。最后 $\sum_{j\ne i}H_{ij}(v^1)\le c_a+1+C_\beta$，结合对角界即得 (14)。

**出现局部削弱的概率。** 用全盒磁窗的振幅倾斜 $\widehat\mu$。选择环面上的一个独立顶点集 $I$，例如取黑色子格。先耦合 $I$ 内的所有振幅，再按任意固定次序耦合剩余点，各步均用同一随机分位数。这样得到一对 $r^0\le r^1$，在第二阶段的任何一步，未倾斜的 $r_j^0$ 满足
$$
 \Pr(r_j^0\ge1-\epsilon\mid\text{前面的全部分位数})\ge
        e^{-12\beta}[1-(1-\epsilon)^a]=:p_\epsilon>0.
$$
确实，在未倾斜的原自旋律中，给定其余全部自旋的单点密度相对于原先验至少为 $e^{-12\beta}$，保留较少信息也成立。分位数构造中每步未倾斜的边缘只用先前未倾斜的坐标。故对每个 $i\in I$，给定第一阶段时，其六个邻居全部满足 $v_j^0\le\epsilon$ 的概率至少 $p_\epsilon^6$，此时整个线段上这些坐标均不超过 $\epsilon$。

在 (5) 的 $\mathbb Q$ 中先限制指标 $i\in I$，其概率为 $1/2$。给定这一指标，$v_i^t$ 的密度仍为 $c_a u(1-u)^a$，且用于偏置的 $r_i^1-r_i^0$ 和 $v_i^t$ 只涉及第一阶段和 $t$。因而
$$
 \mathbb Q\left(\max_{j\in D_i} v_j^t\le\epsilon\right)
 \ge\frac{p_\epsilon^6}2\int_0^\epsilon c_a u(1-u)^a\,du=:q>0.
$$
选 $\epsilon>0$ 充分小，(14) 的上界至多为 $c_a-\eta$，其中 $\eta>0$ 固定。若 $\sup K_i<c_a+\delta$，则 $\mathbb E_{\mathbb Q}K_i\le c_a-q\eta+\delta$。取 $0<\delta<\min(1,q\eta/2)$，与 (8) 的饱和结论矛盾，即证 (13)。

(13) 排除的是对所有振幅取上确界得到的证明。它没有给出 (5) 中实际加权平均超过阈值的例子，亦没有反驳磁化的温度单调性。

## 在平均振幅处固定一个点

还有一个精确的局部表示。置 $u_*=1/(a+1)=2/N$，记
$$
 d_i=\mu(V_i)-\mu_{xy}(V_i).
$$
则
$$
 \boxed{\quad
 d_i=\mu(V_i\mid v_i=u_*)-\mu_{xy}(V_i\mid v_i=u_*).
 \quad}                                                             \tag{15}
$$
且对 $N=3,4$ 有
$$
 0\le d_i,\qquad
 \beta\partial_\beta\log(\beta G_{xy})\le
                   \mathbb E_{xy}|\operatorname{Range}\gamma| .        \tag{16}
$$
固定坐标后的条件律取有限图的连续版本。式 (15) 的要点是可以消除 $V_i$ 沿自身振幅的变动。更一般地，令 $w$ 关于 $\operatorname{Beta}(1,a)$ 可积，并满足
$$
 \int w\,d\operatorname{Beta}(1,a)=1,\qquad
 \int v w(v)\,d\operatorname{Beta}(1,a)=u_*.
$$
那么 $\mu(V_i),\mu_{xy}(V_i)$ 中都可将 $V_i$ 换成 $w(v_i)V_i$。特别可取
$$
 w(v)=(a+2)v\left(2-\tfrac12(a+3)v\right),
$$
它在 $N=3,4$ 非负，在 $N=4$ 恰为 $6v(1-v)$。如此作单点替换后，原始自旋中的估计量无需除以小的 $v_i$。

**证明。** 注意 $V_i$ 是给定全部 $r$ 时
$$
 \mathscr V_i=\frac{\beta}{2v_i}\sum_j J_{ij}Y_i\cdot Y_j
$$
的条件期望。因两方向块条件独立，$F_{xy} V_i$ 是 $(X_x\cdot X_y)\mathscr V_i$ 的条件期望。给定 $s_i=s$ 后，张量 $\langle s_x^b s_y^c s_j^d\mid s_i=s\rangle$ 是
$$
 s_b s_c s_d,\quad s_b\delta_{cd},\quad
 s_c\delta_{bd},\quad s_d\delta_{bc}
$$
的线性组合，系数与 $s$ 无关。这由在 $s$ 的正交补上作正交平均即得。取 $b=c$ 在第一块内求和，$d$ 在第二块内与 $s_d$ 收缩。结果为 $v_i$ 乘关于 $v_i$ 的至多一次多项式。重复格点同样成立。故 $\mu(F_{xy}V_i\mid v_i)$ 关于 $v_i$ 仿射，而 $\mu(V_i\mid v_i)$ 为常数。将 $v_i$ 固定到均值就等同于原平均。又由 (1)，在 $v_i=u_*$ 处两种边缘密度相等，$\mu(F_{xy}\mid v_i=u_*)=\mu(F_{xy})$。得 (15) 及上述所有权替换。

给定 $v_i=u_*$ 后，其余 $r$ 的格条件保持。$N=3,4$ 时 $F_{xy}$ 递增，$V_i$ 随任一其它 $r_j$ 不增，因为 XY 配分的振幅混合对数导数非负。故
$$
 d_i=\frac{-\operatorname{Cov}_{\mu}(F_{xy},V_i\mid v_i=u_*)}
                 {\mu(F_{xy})}\ge0 .
$$
这与 (3) 合起来给 (16)。所缺的反方向为控制这些条件负协方差的总量。

## 两种方向块共同分配一次访问

以下允许改变分块。令第一、二块的维数为 $k,l\in\{1,2\}$，$k+l=N$，写 $r=|X_i|^2$，$p=k/N$。取 $x\ne y$，在给定 $r$ 的完整自旋律中写
$$
 T=X_x\cdot X_y,\qquad
 U_i^X=\tfrac\beta{2r}\sum_j J_{ij} X_i\cdot X_j,\qquad
 U_i^Y=\tfrac\beta{2(1-r)}\sum_j J_{ij} Y_i\cdot Y_j .
$$
令
$$
 A_i(r)=\frac{\operatorname{Cov}(T,U_i^X\mid r)}{pG_{xy}},
 \qquad B_i(r)=\frac{-\operatorname{Cov}(T,U_i^Y\mid r)}{pG_{xy}}.
$$
则 $A_i(r),B_i(r)\ge0$。对于前者，给定所有振幅后第一块内的两个点积协方差非负，且两条件均值都随第一块振幅上升。后者用条件独立和相反方向的单调性。固定一个振幅仍保留其余振幅的格条件。两个读数均为 $r$ 的仿射函数，由 (15) 的张量收缩证明即可。这次两个 $U$ 均在完整自旋律内使用，不能预先都换成条件均值。

拆点证明给出
$$
 \frac{\langle T\mid r\rangle}{pG_{xy}}=1-b_i+b_i r/p .
$$
微分左边，只要对含振幅的插入本身及两块的邻边求导。再在 $r=p$ 处用右边恒等于一，得
$$
 A_i(p)+B_i(p)=\frac{b_i-\mathbf1_{i\in\{x,y\}}/2}{p}.
$$
另一方面，对所有邻边的共同倍率 $p_i$ 微分。$r_i$ 的单点边缘不依赖 $p_i$，且在 $r=p$ 时给定振幅的插入均值总等于 $pG_{xy}$，故
$$
 \frac12\partial_{p_i}\log G_{xy}
   =p A_i(p)-(1-p)B_i(p)
   =b_i-\tfrac12\mathbf1_{i\in\{x,y\}}-B_i(p).                          \tag{17}
$$
两块的维数都会影响 $B_i$ 的定义，但 (17) 表明在各自平均振幅处读出的 $B_i(p)$ 实际与分块选择无关。取 $k=2$ 得对于 $N=3,4$，
$$
 -\frac{N-2}{2}\left(b_i-\tfrac12\mathbf1_{i\in\{x,y\}}\right)
 \le\frac12\partial_{p_i}\log G_{xy}
 \le b_i-\tfrac12\mathbf1_{i\in\{x,y\}}.                            \tag{18}
$$
这些导数都在原图 $p_i=1$ 读取。特别在 $N=3$ 中，可能的负导数绝对值上界是正上界的一半。两端的邻边同时变化与一条边单独变化是不同的估计。

## 去单点后的均方误差

回到周期盒与 $k=N-2$，置 $p=k/N$，$\gamma=2(N-k)/(k(N+2))$，沿用 (10) 的 $R$。记 $P$ 为第一块的正交投影。则
$$
 \|R\|_{L^2(\mu)}^2
 \le (1+\gamma)\frac{\operatorname{Var}|M|^2}{U_\Lambda^2}
                 +\gamma\left(1-\frac{\widehat b^2}{b_\circ}\right).    \tag{19}
$$
这两个加项的和非负，末项本身未单独断言符号。事实上，$\widehat L$ 是 $|PM|^2/(p U_\Lambda)$ 在给定所有振幅后的条件均值，$L_\circ=\operatorname{tr}(PQ)/p$。用单点条件均值或球面四阶矩有
$$
 \operatorname{Var} L_\circ=\gamma b_\circ,\qquad
 \operatorname{Cov}(\widehat L,L_\circ)=\gamma\widehat b.
$$
由总旋转不变性，$\mathbb E|PM|^4=p^2(1+\gamma)\mathbb E|M|^4$。条件 Jensen 后再扣去对 $L_\circ-1$ 的正交投影即为 (19)。

因 (8)、(11) 和 $|M|\to m$，在每个有序温度都有 $\|R\|_2\to0$。可结合 (15) 的多项式权，把 (10) 中 $S$ 换成
$$
 S_w=\sum_i w(v_i)V_i(v)
$$
再减去任意各点函数之和。这在 $\mu_\circ$ 中同样合法，因为 (15) 的张量收缩也适用于 $x=y$。每个 $w(v_i)V_i$ 是有界的局部自旋多项式给定振幅后的条件期望。由 (19) 和 Cauchy，(10) 中未控误差的绝对值至多为右侧平方根乘 $S_w$ 到单点函数和的 $L^2(\mu)$ 距离。这个距离未被证明有足够小的增长率，故仍未排除 (12)。

## 两端和割点的温度单调性

对 $N=3,4$，取 $x\ne y$，$k=2$ 和 $p=2/N$，令 $E_i=\frac\beta2\sum_j J_{ij}G_{ij}$。则
$$
 \boxed{\quad
 \tfrac12\partial_{p_i}\log G_{xy}
 \ge -\frac{N-2}{N}\min\left\{
     \frac N2(b_i-\tfrac12\mathbf1_{i\in\{x,y\}}),\ (1-b_i) E_i
                         \right\}.
 \quad}                                                             \tag{20}
$$
特别地，若 $i$ 是端点，或者在每条从 $x$ 到 $y$ 的正耦合路径上，则增大该点所有邻边的共同倍率，点积二点函数不减。倍率在正轴任意选取都可重新作为原图，零处由连续性补上。

确实，对 (17) 的条件插入均值在任意 $0<r<1$ 微分，得到
$$
 A_i(r)+B_i(r)=\frac{b_i-\mathbf1_{i\in\{x,y\}}/2}{p}.
$$
端点情形使用 $b_i=1$，此时对显式因子 $\sqrt r$ 求导给归一化后的 $1/(2p)$。因此由 (17) 和仿射性，
$$
 \tfrac12\partial_{p_i}\log G_{xy}=p A_i(1)-(1-p)B_i(0).
$$
在任一 $r$ 下，$\langle U_i^Y\mid r\rangle=E_i$。且 $\langle T U_i^Y\mid r\rangle\ge0$，因给定全部振幅后两个方向块独立，各自的点积均值非负。故
$$
 0\le B_i(0)\le (1-b_i)E_i.
$$
与 (18) 合并得 (20)。同一证明还给出 $x=y$ 标记时对其它点的仿射比较，但此时 $G_{xx}=1$ 本身不变。

此结果没有丢掉第一块方向在固定振幅下的正关联项。若对任意辅助图的某个点 $i$ 删除后，$x,y$ 虽不分离但绕过 $i$ 的开路概率很小，则 (20) 用的正是这个概率。对于周期三维有序区的大磁窗，访与不访两种事件都可有正密度，所以 (20) 还不能推出无重入。

端点的比较还可以定量化。若 $i=x$ 或 $i=y$，记 $D=\beta\sum_j J_{ij}$，则
$$
              \partial_{p_i}\log G_{xy}\ge e^{-2D}.                    \tag{21}
$$
设 $i=x$。把 $s_x$ 固定为第一轴，余下图上出现非负同向场 $h_j=\beta J_{xj}$。此时 $G_{xy}$ 是第一分量 $L_y$ 的均值，其对 $p_x$ 的导数是 $L_y$ 与 $H=\sum h_j L_j$ 的协方差。取含第一轴的二维方向块。在给定振幅的 XY 模型中，
$$
 \operatorname{Cov}_{r,h}(L_y,H)
 \ge e^{-2D}\operatorname{Cov}_{r,0}(L_y,H)
 \ge e^{-2D}\langle L_y\rangle_{r,h}.
$$
第一步用双角平方给未归一化协方差关于场边的非负系数，分母配分之比至多 $e^{2D}$。第二步用同块 XY 的 Ward 和横向核随非负场下降，实际分量 $L_j$ 已含相应振幅。最后，$\langle L_y\rangle_{r,h}$ 与 $\langle H\rangle_{r,h}$ 都随第一块振幅递增，所以全协方差至少是条件协方差的均值。这就给出 (21)。若 $i$ 是不同于端点的必经割点，则 $G_{xy}=G_{xi}G_{iy}$，因为给定 $s_i$ 两侧独立且各侧条件均值由旋转对称平行于 $s_i$。相同证明给此时的下界 $2e^{-2D}$。

最后，令 $P$ 为去掉 $x,y$ 后的必经割点集合，$D_i=\beta\sum_j J_{ij}$。合并上述逐点界得到
$$
 \beta\partial_\beta\log G_{xy}
 \ge \tfrac12(e^{-2D_x}+e^{-2D_y})
     +\sum_{i\in P}e^{-2D_i}
     -\tfrac{N-2}{2}\sum_{i\notin P\cup\{x,y\}}
              \min\{b_i,\ 2(1-b_i) E_i/N\} .
$$
这给出了只读开路访问、邻边均值和度数的充分条件。若有只经过一个割点连接、内部不含两端的支块，可先将它积分掉，它对割点只给一个常数。树上先这样删去两端间简单路径之外的所有分支，余图的负项为零。原图的开路可以绕入分支，不能直接按简单路径计数。对于极长的非树图，式中所有与开路访问非完全确定的点仍需累计，不能将这个有限图条件直接应用于一般三维环面。
