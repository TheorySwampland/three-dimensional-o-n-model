# 任意弱双端的一访不能集中在稀疏内点

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。沿用[双弱端一访](pair.md)的局部完整有限图、立方格块 $Q$、两种允许的增广图、任意两枚普通端 $x,y$ 及尺度 $g_s,b_s,\Gamma_s$。记
$$
       n=|Q|=s^3,\qquad K(i,v)=C(2i-2v),\qquad
       h_i=C(2i-x-y),\qquad H=\frac1{2\Gamma_s}\sum_{i\in Q}h_i .
$$
此处 $K$ 是二荷核。$h_i$ 是同一张零场图中普通桥访问 $i$ 的质量，也是该点绝对时间积分的两倍。允许 $x,y$ 在格块内、二者重合或取共同自由场点。下列结论不要求标准柱曲率界。

## 结论

对任意固定 $0<\zeta<(3-2D_2)/3$，任意 $E\subseteq Q$ 及 $v\in Q$，
$$
 \boxed{\qquad
     \sum_{i\in E}h_i\le C_\zeta
                \left(\frac{|E|}{n}\right)^\zeta\sum_{i\in Q}h_i ,
         \qquad h_v\ge c\,\frac1n\sum_{i\in Q}h_i .
   \qquad}                                                         \tag{1}
$$
$\zeta>0$ 靠[二荷指数严格小于 $3/2$](../endpoint/coincidence.md)。两枚端即使都只有极小响应，常数也不变。逐标签求和即可允许非负混合端。

## 局部二荷下界

在完整邻域内，对固定 $\epsilon>0$ 及 $i,v\in Q$、$|i-v|_\infty\ge\epsilon s$，
$$
                  c b_s^2\le K(i,v)\le C_\epsilon b_s^2 .           \tag{2}
$$
上界是[内区二荷 (1)](../amplitude/interior.md)或[弱磁化平面 (1)](../amplitude/layer.md)在齐次场的结果。说明下界只要把完整邻域的固定倍率取足够大，它对任意距离至多 $s$ 的点对都成立。先撤场，在有限自由盒内处理轴向距离 $4s$。取关于中面反射 $\vartheta$ 对称的自由立方盒，边长为 $s$ 的充分大固定倍，端点 $0,4s e_1$ 互为镜像。两枚普通点 $u,w$ 放在轴坐标介于 $3s$ 与 $4s$ 的两座分离小块中，彼此相距 $\asymp s$。可选一对使
$$
                         C(2\cdot0-u-w)\gtrsim b_s g_s .
$$
确实由[内点三点的留盒](../amplitude/late.md#一枚未动的标记)先取三个分离小块，将标记也在原点的小块上求和。删去出大盒的普通桥损失至多半数，再选一个标记点并整体平移到原点。上述两个普通块只须先留有小固定比例的平移余地，平移后的大盒也可由原先的反射对称盒包含，用 Ginibre 恢复即可。由[反射 Cauchy (4)](../../large-charge/pointmirror.md#反射和链)在此有限盒中有
$$
       C(2\cdot0-u-w)^2\le 2 K(0,4s e_1)G(u,\vartheta u)G(w,\vartheta w)
                              \lesssim K(0,4s e_1)g_s^2 .
$$
轴向下界得证。对一般位移，先在所需轴向长度作一次坐标缩短，再至多两次[对角反射拆开坐标](../../switch/visit/macro.md#移动插入)。每次先用 Ginibre 置入更大的关于本次镜面对称的自由盒，再用同侧比较。镜面都在原点 $O(s)$ 范围，固定三次仍只需原先开得足够大的完整邻域。小的有界 $s$ 可直接保留有限连通子图。

## 两条重配开迹的共同标记

固定 $v\in Q$。按[双定向数 (1)](../../switch/identity.md#定向数)，在第一份图取外荷 $x+y-2v$，第二份取真空，分别除以真空配分。在和方向 $\alpha$ 逐点均匀配对，差方向 $\eta$ 不配对，二者的外荷此时都是 $x+y-2v$。得到质量 $h_v$ 的正测度 $\mathcal M_v$，有两条从 $x,y$ 到两枚 $v$ 标签的有向开迹。对每个有 $a\ge2$ 个接合的点，在 $a$ 个接合内均匀取两个，各点独立。令 $B_i$ 表示点 $i$ 的两个所选接合分属两条开迹，接合不足时取空事件。

直接沿用[两路共同访问 (3)、(4)](../../large-charge/jointgate.md#同号相连和单点标记)的拆点证明，得
$$
              \tfrac16 h_i K(i,v)
                    \le\mathcal M_v(B_i)\le h_i K(i,v).             \tag{3}
$$
事实上，两路都访 $i$ 的事件就是暂不在 $i$ 配对时四段外腿都到 $i$。反向两枚 $v$ 所属的外段后，$\alpha$ 外荷成为 $x+y+2v-4i$，$\eta$ 不变，故其质量恰为 $h_i K(i,v)$。反向前在 $i$ 补配时两路分别插入 $j,k$ 段返回，各 $j+k\le a-2$ 的取法等多。平均 $(j+1)(k+1)/\binom a2$ 至少为 $1/6$。这里无须指定两枚 $v$ 的分派。重合标签的零长段仍计。

设互异的 $i_1,\ldots,i_m$ 都满足 $B_{i_t}$，$m$ 为奇数。在第一路上所选接合按下标顺序出现，在第二路上按同序或逆序出现。令 $\sigma_t=(-1)^{t-1}$。这一事件的质量至多为
$$
 C_m\, C\left(2\sum_t\sigma_t i_t-x-y\right)
           C\left(2\sum_t\sigma_t i_t-2v\right).                    \tag{4}
$$
这是[奇数个标记同时转向](../../large-charge/jointgate.md#奇数个标记同时转向)中改变原物理源后的两份读数。具体地，切开每枚标记的两个接合，将全部开段定向为四个原端同取正号，在标记 $i_t$ 添四枚 $-\sigma_t$ 的端。奇数保证逆序时符号不变。每次切口的配对分母和随机选择贡献比至多为 $(a+2)!/[a!\binom a2]\le12$，重建所需的端头和方向选择总数只依赖 $m$。$\eta$ 仍为 $x+y-2v$，故两物理源是 $x+y-2\sum_t\sigma_t i_t$ 与 $2v-2\sum_t\sigma_t i_t$。去掉连接限制即得 (4)。这里没有对含弱端的那一份放大到全格。

## 两个尺度的分离项

令 $P\subset Q$ 是距 $v$ 至少 $\epsilon s$ 的立方格块，记
$$
   \Lambda_r=r^3 b_r^2,\qquad
       N_U=\sum_{i\in E\cap U}\mathbf1_{B_i},\qquad
       \delta=|E|/n .
$$
在边长 $r$ 的 $U\subseteq P$ 中求和 (4)，只保留互距至少 $r/L$ 的 $i_t\in E\cap U$，并可额外要求它们距 $x,y$ 至少 $r/L$，$L$ 是之后选的大整数。若为场点则无此距离要求。令 $S_m(U)$ 计这些满足顺序条件的有序取法。断言对充分大的固定奇数 $m$ 及充分大的 $r$ 有
$$
     \mathcal M_v(S_m(U))
        \lesssim_{m,L,\epsilon}
          b_s H\,\Lambda_r^m(s/r)^{12}
                  \min\{1,\delta(s/r)^3\}^{m-4}.                   \tag{5}
$$

* 式 (4) 的第二份是局部中性表，至多 $C_{m,L,\epsilon} b_s b_r^m$，因 $v$ 的最近距离至少 $\epsilon s$。这是[最近距离的点态矩](../amplitude/external.md)与[增广图检查](pair.md#同时保留两条弱链)。
* 式 (4) 的第一份在有序表上求和，至多
$$
       C_{m,L}\, H (s/r)^{12}(r^3 b_r)^m
                  \min\{1,\delta(s/r)^3\}^{m-4}.
$$
确实，[同时交换两枚弱端 (3)](../../non-gaussianity/fourarm/pair.md#同时交换两枚弱端)取 $e=0$，使用大格块 $Q$、子格块 $U$。其右端的 $Z$ 由该文的吸收及[双窗合并 (4)](pair.md#两枚端点可在窗内或取场点)至多 $CH$。再由[分离项中的未用坐标](../../non-gaussianity/fourarm/sparse.md#分离项中的未用坐标)，最多四枚位置还需随保留的弱链求和，其余每一枚可按 $|E\cap U|/r^3$ 计费。该步只在与弱端分离的表上使用。小端相撞的项留到分格处理。

两项相乘即为 (5)。特别在 $s$ 尺度，$\Lambda_s$ 来自两份各有一个 $b_s$，这是下面可以给出任意稀疏幂 $\zeta<(3-2D_2)/3$ 的原因。

## 对共同标记作分格

选 $\rho>D_2$ 使 $a=3-2\rho>3\zeta$，再取充分大的奇数 $m$ 使
$$
             \zeta m<m-4,\qquad (a-3\zeta)m>15 .
$$
声称当 $P$ 的边长在 $[\epsilon s,s]$ 内时，
$$
       \mathcal M_v(N_P^m)\lesssim_{m,\epsilon,\zeta}
                     b_s H\,\Lambda_s^m\delta^{\zeta m}.            \tag{6}
$$
这里 $\mathcal M_v$ 作用于函数表示未归一积分。设 $E$ 非空。在格块 $U$ 中，对 $N_U$ 个成功点作有放回均匀抽样，抽 $(m-1)^2+1$ 次。若有至少一半概率达到 (5) 中的分离要求，则按第一路的经过次序重排，再看第二路上的排列，必有长度 $m$ 的递增或递减子列。固定样本在抽样槽上取并集，得到 $N_U^m\le C_m S_m(U)$。这里先在同一份样本内挑出子列，未将矩阶从 $m$ 提至抽样次数。

否则某个直径为 $O(r/L)$ 的小格块至少承载 $c_m N_U$ 个成功点。确实要么有一对过近，要么有一点太近某个固定端，按抽样槽求和即可。因此每轴分成 $L$ 份并用有界重叠、边长在 $[r/(2L),2r/L]$ 的立方子格块 $U'$ 覆盖后，
$$
    \mathcal M_v(N_U^m)
       \le C_m\sum_{U'}\mathcal M_v(N_{U'}^m)
                +C_m\mathcal M_v(S_m(U)) ,
$$
子格数至多 $C L^3$。

令 $e=(a-3\zeta)m-12>3$。因 $\Lambda_r/\Lambda_s\lesssim(r/s)^a$，(5) 至多为
$$
                  C_{m,L,\epsilon}\, b_s H\,\Lambda_s^m
                              \delta^{\zeta m}(r/s)^e .
$$
选 $L$ 使 $C_m C L^3(2/L)^e<1/2$。有界 $r$ 时，由 (2)、(3) 及 $N_U\le r^3$，
$$
          \mathcal M_v(N_U^m)
               \lesssim_{m,L,\epsilon} b_s^2\sum_{i\in Q}h_i
               \lesssim b_s H\,\Lambda_s .
$$
这也可由上式吸收，因为 $\delta\ge s^{-3}$、$\Lambda_s\gtrsim s^a$，从而 $\Lambda_s^m\delta^{\zeta m}s^{-e}\gtrsim s^{12}$。按子格递推即得 (6)。

## 从共同访问回到普通桥

由 (2)、(3)、(6) 和总质量 $\mathcal M_v(1)=h_v$，
$$
  b_s^2\sum_{i\in E\cap P}h_i
      \lesssim_{m,\epsilon,\zeta} h_v^{1-1/m}(b_s H)^{1/m}
                                      \Lambda_s \delta^\zeta .      \tag{7}
$$
先以固定比例格块 $P$ 覆盖 $Q$，每块边长约 $s/8$。对每块可在距其至少 $s/8$ 的 $Q$ 内取 $v$ 使 $h_v\lesssim b_s H$，因为这样的候选点占固定比例。分别应用 (7)，由 $\Lambda_s=s^3 b_s^2$ 得到 (1) 第一式。

再固定任意 $v\in Q$。由第一式，取足够小的固定 $\epsilon>0$ 后，距 $v$ 小于 $4\epsilon s$ 的点合计至多承载一半的 $h_i$。用 $O_\epsilon(1)$ 座与 $v$ 距离至少 $\epsilon s$、边长在 $[\epsilon s,2\epsilon s]$ 内的格块覆盖其余点，取 $E=Q$ 再用 (7)。若 $H>0$，约去 $(b_s H)^{1/m}$ 即得 $h_v\gtrsim b_s H$。有界的 $s$ 可用[有界荷的局部换位](../../embedding/energy.md#有界电荷的局部换位)。这证明 (1)。
