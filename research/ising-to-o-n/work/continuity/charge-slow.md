# XY 的慢增长荷与单个尾部检验

固定三维零场最近邻 XY 和 $0<\beta<\infty$。方形横截面边长为 $L$，可取自由或周期侧壁。沿用[化学势](../lee/potential.md)的体增压 $g$、无限时间相对真空的荷能量 $E_L(j)$ 和差分 $\Delta E_L(j)=E_L(j)-E_L(j-1)$。时间取周期 $L$ 时，$W$ 表示穿过时间接缝的净绕数。以下为研究证明，待复核。

## 一　结论

在充分大的二进边长 $L$ 上各取一个正整数 $q_L$，要求
$$
    q_L\longrightarrow\infty,\qquad y_L=\sqrt{q_L}/L\to0,
                    \qquad\liminf_L y_{2L}/y_L>0 .
$$
例如 $q_L=\lceil\log\log L\rceil$ 或 $q_L=\lceil L^\alpha\rceil$，任意 $0<\alpha<2$。侧壁也可按 $L$ 选择。下列条件等价，
$$
 \begin{aligned}
 &g(u)=O(|u|^3)\qquad (u\to0),\\
 &\liminf_L \Delta E_L(q_L)/y_L>0,\\
 &\liminf_L L E_L(q_L)/q_L^{3/2}>0,\\
 &\liminf_L \frac{-\log\Pr(|W|\ge q_L)}{q_L^{3/2}}>0 .
 \end{aligned}                                                       \tag{1}
$$
若 $\beta\le\beta_{\rm ord}$ 且 $\liminf q_L/L^{2/3}>0$，还等价于将末行换成**单个原子** $W=q_L$。对更慢增长的荷，下面用的是整个尾部。

这把[单个荷数检验](charge-test.md)中 XY 的增长要求降到任意慢。取 $\beta=\beta_*$ 或 $\beta_{\rm ord}$，(1) 任一项都给出非高斯重构子列以及非接触极限的[严格四阶亏损](response-volume.md#定理)。尚未在这两个温度证出 (1)。

## 二　横向拼接和纪录半径

设 $\sup_R\mathcal T_R=\infty$，等价于 (1) 第一项失败。由[自由截面纪录 (1)](../lee/spectrum.md)，有 $R\to\infty$、$J_R\to\infty$，在自由侧壁的 $S=8R+1$ 方截面中，
$$
                   E_S(j)\le C j/R\qquad(0\le j\le J_R).
$$
对 $L\ge S$，可把 $m=\lfloor L/S\rfloor^2$ 个这样的正方形放进截面。对任意非负整数 $j_1,\ldots,j_m$，
$$
           E_L\Big(\sum_i j_i\Big)\le\sum_i E_S(j_i).                 \tag{2}
$$
确实，对任意实化学势 $u$，由[纯虚偏移的加边单调性](../lee/potential.md#无限柱和横向平铺)，大截面的总增压至少是各小截面的总增压之和，余区可先全部断开。故大截面任一 $u$ 下的对偶式 $u\sum_i j_i-L^2 g_L(u)$ 至多是右边。按[整数荷凸性](../lee/spectrum.md#傅里叶系数与凸性)，对 $u$ 取上确界即为左边。两种侧壁均可这样加边。

固定 $B>1$。对每个纪录 $R$，取第一次 $y_L\le B/R$ 的二进边长，从序列的固定起点开始。则 $L\to\infty$，并有 $bB/R\le y_L\le B/R$，其中 $b>0$ 与 $B$ 无关。又 $L/R\ge\sqrt{q_L}/B\to\infty$。于是
$$
                  2q_L/m\le 8 S^2 y_L^2\le C'B^2 .
$$
终有 $m J_R\ge 2q_L$。把 $2q_L$ 分配到各小截面，每个至多 $J_R$，由 (2) 及凸性，
$$
         \frac{E_L(q_L)}{q_L}\le\Delta E_L(q_L)
         \le\frac{E_L(2q_L)}{q_L}\le\frac{2C}{R}
                                    \le\frac{2C}{bB}\,y_L.
$$
送 $B\to\infty$，即得第二项推出第一项。这一步无须对纪录的间距或 $J_R$ 的增长率提出要求。

反过来若第一项成立，[立方绕数尾界 (1)](../embedding/association/tail.md)给周期立方体的第四项。对自由侧壁，同一页的矩母函数上界由纯虚偏移加边单调性传下，再取 $s=c\sqrt{q_L}$ 作 Chernoff 估计即可。第三项推出第二项只用凸性。余下只需从第四项推出第三项。

## 三　用尾部本身支付真空热迹

这里横截面可为任意有限连通铁磁 XY 图，时间周期为任意整数 $a\ge4$，各层相同。记转移为 $K$，归一化热迹的对数为 $H(a)=\log\operatorname{Tr}(K/\|K\|)^a$，相对能量为 $E(q)$。对整数 $q\ge1$ 令 $r=-\log\Pr(|W|\ge q)$。有绝对常数 $C$ 使
$$
  \boxed{\qquad
      H(a)\le C(1+q^2/r)\quad(r\ge1),\qquad
                    r\le aE(q)+Cq .
        \qquad}                                                     \tag{3}
$$
因此在 $r\gtrsim q^{3/2}$ 时，扣掉热迹只付 $O(\sqrt q)$。上界与横截面积及时间周期无关。

写 $p_j=\Pr(W=j)$，$v_j=p_j/p_0$。特征函数 $\Phi$ 是处处正的实角配分比，故 $0\le v_j\le1$。由[固定荷双盖内积 (4)](../large-charge/distinct.md#两个共同重数读数)，
$$
                          v_{2j}\ge v_j^4.                           \tag{4}
$$
具体地取无横移，两份系统和角、差角中条件绕数 $2j$ 与 $0$ 的概率函数，按共同边重数的概率取内积。其内积为 $p_j^2$，平方范数分别为 $p_{2j}p_0,p_0^2$，Cauchy 即给 (4)。等价地，把时间接缝角作为一个额外 Haar 变量，对每条边用包含该角的整数线性形式，[双定向平方恒等式 (3)](../infrared/sharpness/flow.md#平方恒等式)原样适用。

设 $r\ge1$，写 $d=1/p_0$。由 $p_j\le p_0$ 有 $d\le (2q-1)/(1-e^{-r})\le4q$。我们证明
$$
                         d\le C(1+q/\sqrt r).                        \tag{5}
$$
只需考虑 $d\ge16$。正负对称且 $|j|<d/8$ 的质量至多 $1/4+1/d$，故 $d/8\le j<q$ 的正侧质量至少为绝对正常数。按 $h_i=2^i d/8$、$i\ge0$ 分组，至少一组 $S_i=[h_i,2h_i)\cap[1,q)\cap\mathbb Z$ 有质量 $\ge c\,2^{-i}$。取最小的 $k\ge0$ 使 $2^k h_i\ge q$。在这组上，$j\mapsto 2^k j$ 单射且像落在尾部。由 (4) 和 Jensen，置 $n=|S_i|$，
$$
 e^{-r}\ge \frac1d\sum_{j\in S_i}v_j^{4^k}
       \ge \frac nd\left(\frac{c\,2^{-i}d}n\right)^{4^k}
       \ge c'\,2^i\left(c''\,4^{-i}\right)^{4^k}.
$$
末步用 $n\le 2h_i$ 及中式随 $n$ 不增。因 $4^k\le C4^{-i}q^2/d^2$，得到 $r\le C(i+1)4^{-i}q^2/d^2\le C' q^2/d^2$。这证明 (5)。

最后令 $D=-\log\Phi$、$M=\max D$。对每个 $t>0$ 记 $b(t)$ 为圆上 $\{D\le t\}$ 的归一化 Haar 测度。按[实角覆盖论证 (1)、(2)](../ising-ii/winding.md#从一个原子到所有实角)，有 $M\le C t/b(t)^2$。事实上取该集互不相交平移的极大族，至多 $1/b(t)$ 个，差集平移覆盖圆。用相交图连通，每个角是至多 $4/b(t)$ 个原集元素之和，再补零按二次幂合并。逐层积分即去掉固定分位数估计中的对数，
$$
    \sqrt M\,p_0=\int_0^\infty e^{-t}\sqrt M\,b(t)\,dt
                              \le C\int_0^\infty e^{-t}\sqrt t\,dt .
$$
由[热迹双盖 (2)](winding.md#双盖恒等式)和热迹递减，$H(a)\le 2D(\pi/2)\le C d^2$。代入 (5) 得 (3) 第一式。尾内保留荷 $q$ 的首态有 $r\le a E(q)+H(a)$。若 $r\ge q$ 就用第一式，若 $r<q$ 则直接得 (3) 第二式。

取 $a=L$ 证明了 (1) 末项推出第三项。单原子版本只需额外核对其充分性。若 $\beta\le\beta_{\rm ord}$，由[零磁化区 (2)](onset.md#定理)及[双盖与角代价 (2)、(3)](winding.md#双盖恒等式)，周期立方体 $H(L)\le C\operatorname{Var} W=o(L)$。自由侧壁的方差由纯虚偏移单调性在零处取二阶导数知不更大。故当 $q_L\gtrsim L^{2/3}$ 时，在原子上只保留首态即得
$$
               -\log\Pr(W=q_L)\le L E_L(q_L)+o(q_L^{3/2}).
$$
这一步保留了增长限制，(4) 的倍增并不保证落在一个预先指定的整数上。
