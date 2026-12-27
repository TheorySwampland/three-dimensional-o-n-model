# 真实齐次列的字母表示与共同固定读数

**研究推导，待复核。** 取[真角齐次列](homogeneous.md)，报告倍率 $b=B^d$，$d$ 固定正整数，按[两种倍率的选择](../leaf/formal.md#磁表倍率可以先固定)设置。$S_j=e^s b^j$ 为真实参照 $q_j$ 的格胞边长。共同选择 $B^{-k_0}=\epsilon_0$ 足够小，$b$ 充分大，在[位移及私人核](carrier.md)和[小胞划分](subcell.md)中使用同一 $\epsilon_0$。$n(j)=dj-k_0$，$r_{n(j)}=\epsilon_0 S_j$。为免混淆，本页用 $C_j^{\rm rep},f_j,g_j$ 表[移动参照](mobile.md#场模板及移动投影)的有界字母制备和外行，$F,G,C$ 留作磁表模板。固定次数的相对时移均以 $j$ 计。

## 字母势与物理实现

写 $N$ 为前页的半窗宽，$K=\lfloor N/(4d)\rfloor$。对 $|j|\le K$，令
$$
                   X_j=(L_0\epsilon_0)^{-3}H_{n(j)}(z) .
$$
其在原壁的一阶为 $C e^{\gamma |j|}|z|$ 以下，$X_{j+1}=A_j X_j+O_\infty(e^{-cN}|z|)$，其中 $A_j=b^3 T_j$ 是[同一原格壁预测](carrier.md#两种位移集合)。$\gamma>0$ 可以任取预定小数，使用前页时把它除以 $d$。存在等变零和核 $Z_j$ 使字母势
$$
             \Theta_j(z)=\mathfrak A_j^* X_j+\mathfrak I_j Z_j
$$
有以下性质。任意有限预选的矩 $p>1$ 和层权 $m$，取 $\gamma$ 足够小，则
$$
 \boxed{\begin{aligned}
       \|Z_j\|_{j,1}+\|\Theta_j(z)\|_{p,m;q_j}
                                     &\le C_{p,m} e^{\gamma |j|}|z|,\\
       \|\Theta_{j+1}(z)-\mathcal P_j\Theta_j(z)\|_{p,m;q_{j+1}}
                                     &\le C_{p,m} e^{-cN}|z| .
 \end{aligned}}                                                       \tag{1}
$$
另有 $Z_j$、$X_j$ 的上确界粗界 $C e^{C N}|z|$。此处 $\|Z_j\|_{j,1}$ 用[私人自由盒](diagonal.md#私人项)。$Z_j$ 在字母上的意义是一枚局部概率核的一次替换。没有对单独的 $X_j$ 或 $Z_j$ 索取 $p$ 阶相对上界。

用[小胞的塔式 (2)–(3)](subcell.md#细分格位)，记 $G_j^\square=C_j^\square X_j$。则
$$
       G_{j+1}^\square=\mathcal T_{j+1:j}G_j^\square
                                      +O_\infty(e^{-c N}|z|),
               \qquad m_{j,1}(G_j^\square)\le C e^{\gamma |j|}|z|.
$$
还需要首端在高矩的费用。$C_j^\square$ 用的是 $2r_{n(j)}$ 壁而[标量臂平均 (4)](homogeneous.md#真角壁上的相容实现)写作四倍壁。对本胞内极短的 $S_j/b$ 平移，可直接在二倍壁使用同一证明。具体将[各层分胞](pile.md#单臂)的中间壁由 $2l_j$ 改为 $3l_j/2$，各平移至多 $l_j/100$，初始网胞再缩小固定倍亦可。末端父壁 $2r$ 包住所需子壁，$8r$ 参考含子壁的四倍盒，原证明各次切口均有余量。故对小胞权取常数 $r_{n(j)}^3/(S_j/b)^3$ 即得
$$
                m_{j,p}(G_j^\square)\le C_{p,b}e^{\gamma |j|}|z|.
$$

在 $-K$ 层以 $Z^\square_{-K}=0$ 启动，递推
$$
            Z^\square_{j+1}=B_j Z^\square_j+E_j G_j^\square,
                    \qquad Z_j= Z_j^\square-N_j X_j .
$$
$E_j,N_j$ 是[换壁修正](subcell.md#细分格位)。一阶及[私人高矩 (5)](diagonal.md#私人项)给 $Z_j^\square$ 的任意预选阶至多 $C_p e^{\gamma|j|}|z|$，因为每 $k(p)$ 步的二分之一可以吸收 $e^{k(p)\gamma}$。$N_j X_j$ 单用一阶，仍有同型上盖。于是
$$
            \Theta_j(z)=\mathfrak A_j^\square G_j^\square+
                                            \mathfrak I_j Z_j^\square
$$
给出无层权版本和 (1) 的逐步误差。误差本身为一枚上确界指数小的物理读数的字母预测，故按完整环有共同指数层尾。对 $\Theta_j$ 还须排除因粗模上盖而多付 $N^m$。应用[局部后验的有限矩版 (8)](../equator/overlap.md#换律和局部后验)的同一截幅证明，真实输入就是 $G_j^\square$ 的平移和及 $Z_j^\square/W_j$，二者高于 $p$ 的阶已有上盖，均只读固定格胞距离内的真角和私有数。真实完整环允许内测用这些资料。因此其字母预测有 $C_{p} e^{\gamma |j|}|z|$ 乘指数空间尾，给 (1)。

## 原低层系数

定义
$$
                    a_j(z)=(C_j^{\rm rep})^{-1}g_j X_j .
$$
在原字母链中有[低层递推](signal.md#实际上界和固定长度的极限)的 $M_{i,l},L_{i,l}$。对 $|j|\le K/2$，
$$
 \boxed{\begin{aligned}
         a_j(z)&=\sum_{-K\le i<j} M_{i,j-i} a_i(z)+O(e^{-cN}|z|),\\
     \Theta_j(z)&=\sum_{-K\le i<j} L_{i,j-i} a_i(z)
                                      +O_{p,m;q_j}(e^{-cN}|z|).
 \end{aligned}}                                                       \tag{2}
$$
这里没有模平移差，两式均为实际列的比较。确实从 $-K$ 处的 $X$ 开始，在每层先减去 $f_j a_j(z)$ 再应用 $A_j$，重复展开。每次新列在以后传播中被扣去其自身的低投影，正是 $L_{i,l}$ 的物理表示。故余下初项是 $R_{j:-K} X_{-K}$，另有前一步小误差在 $R$ 下的传播和。按[高层真壁收缩 (2)](mobile.md#场模板及移动投影)，在中央半窗一阶指数小，原始模界乘上各步粗费用仍只为 $e^{CN}|z|$，$M(s)/N\to\infty$ 足够支付高度。配 $g_j$ 即得第一行。对第二行，将同一展开用在 $G_j^\square$ 上推，再传 $Z_j^\square$。各初项和移壁误差按其一阶以及私人二分之一求和；每个新列的字母式恰为 $L_{i,l}$，因为作 $f_i$ 输入时两次表示之差已由 $N_i f_i$ 计入。因而第二行先在字母一阶成立。再以 (1) 及[低层各矩上界](subcell.md#声明)给出的高阶和更高层权插值，余量仍为指数小。若逐层取条件增量，先用一阶上盖和较高矩插值，再以更高层权求和即可。

每个固定 $j$ 时，
$$
                  a_j(z)\longrightarrow
                       (L_0\epsilon_0)^{-3}
                            (C_Q^{\rm rep})^{-1}g_Q z .             \tag{3}
$$
这里 $g_Q$ 是有界报告外行在球面上的极限。该式用[真角实现的固定层极限](homogeneous.md#真角壁上的相容实现)，先在 $H$ 的级数中保留有限项，外行可用有界连续磁窗与互离光滑词联合取极限，余尾按一阶。右侧对 $z$ 单射，因外行在低带满秩。由 (2) 它的像在 $H^{\rm rep}(1)$ 的核，维数恰为 $\dim\mathcal E$，见[报告的单极 (5)](signal.md#观测的行矩阵)。故在此核上预选左坐标，(3) 在实际晚期也是共同可逆的约束。这样即使磁表和报告取不同倍率，仍可用同一批 $\Theta(z)$ 配准所有实际低层。
