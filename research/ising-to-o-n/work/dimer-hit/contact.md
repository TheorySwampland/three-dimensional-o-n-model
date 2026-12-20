# 两副本的异号接触和局部换线

在[两负号系数](parity.md)中，每点次数写成 $2r$。先把该点的半边无色两两配对。一个局部对称作一次访问。每次访问的两条半边必须属于同一副本、同一物理分量。用 $\tau_a=\pm1$ 记访问 $a$ 的副本号，正号共有 $k$ 个，$\alpha=N/2$，$D_N(j)=2^j(\alpha)_j$，$(\alpha)_j$ 为上升阶乘。

## 接触的精确系数

球面局部矩权为 $1/[D_N(k)D_N(r-k)]$。乘以只依赖度数的 $D_N(r)$ 后有
$$
 \frac{D_N(r)}{D_N(k)D_N(r-k)}
   =\sum_{\ell\ge0}\binom k\ell\binom{r-k}\ell\frac{\ell!}{(\alpha)_\ell}
   =\sum_M\frac1{(\alpha)_{|M|}}
           \prod_{ab\in M}\frac{1-\tau_a\tau_b}{2}.                   \tag{1}
$$
第一步是有限 Vandermonde 求和，第二步中 $M$ 遍历访问集上的所有部分匹配。把乘积展开，按保留的带号对重新分组得
$$
 c_{r,0}\sum_M(-1)^{|M|}
       \frac{\prod_{ab\in M}\tau_a\tau_b}
            {\prod_{j=1}^{|M|}(N+2r-2j-1)}.                          \tag{2}
$$
事实上指定 $\ell$ 个带号对后的系数绝对值为
$$
 c_{r,\ell}
 =\frac1{2^\ell(\alpha)_\ell}
   \sum_{j\ge0,\ 2j\le r-2\ell}
    \frac{(r-2\ell)!}{(r-2\ell-2j)!\,4^j j!(\alpha+\ell)_j}
 =\frac{\Gamma(\alpha)\Gamma(\alpha+r-\ell-\tfrac12)}
        {2^\ell\Gamma(\alpha+r/2)\Gamma(\alpha+(r-1)/2)}.
$$
末步仍由有限 Vandermonde 公式，将分子配对成 $(-(r-2\ell)/2)_j((1-r+2\ell)/2)_j$ 即得。取相邻比就有 (2)。

[完全标记高斯](../continuity/trace.md)先验下，相对于普通高斯配对，忽略正常数后局部权为
$$
 (N+2k)(N+2r-2k)=N(N+2r)+r(r-1)-2\sum_{a<b}\tau_a\tau_b .            \tag{3}
$$
所以每点最多有一个带号对，形式与 (2) 的一次项相同。

## 一次局部改接的代价

不钉根，沿所有配对闭合出圈。每圈有独立的物理分量和副本号。一个带号对称为一处接触，其两端分别在各自的访问上。副本号求和后，需要每圈上的接触端数加标记边数为偶数。满足此条件的配置贡献因子 $(2N)^{\#\text{圈}}$，再乘各点接触系数，符号为接触总数的奇偶号。

若某接触两端分属不同的圈，删除这处接触并把两对半边交叉重配，有两种结果。两圈合为一圈，故奇偶条件保持。两个结果的无符号权之和除以原权，在球面情形为
$$
                 (N+2r-2\ell-1)/N>1,
$$
其中 $\ell$ 为该点原有接触数。标记高斯下为 $[N(N+2r)+r(r-1)]/(2N)>1$。两种情况下符号反转。这个比较没有保证从不同负项得到的正项互不重用。固定一种由副本和差指定的线路再做局部抵消也有[全分量障碍](turn.md)。

## 在一条入射腿上消去所有局部接触

另有一条不需要逐个枚举接触的球面恒等式。设 $\phi=(s,t)$，$D=\operatorname{diag}(I,-I)$，固定 $u,v_1,\ldots,v_{2r-1}\in\mathbb R^{2N}$，$r\ge1$。令
$$
 B(s,t)=
 \begin{pmatrix}I&-s t^{\mathsf T}\\-t s^{\mathsf T}&I\end{pmatrix}.
$$
则
$$
 \begin{aligned}
 &(N+2r-2)\mathbb E[(Du\cdot\phi)\prod_a(\phi\cdot v_a)]\\
 &\hspace{20mm}=\sum_a\mathbb E[(DB(s,t)u\cdot v_a)
                          \prod_{b\ne a}(\phi\cdot v_b)] .            \tag{4}
 \end{aligned}
$$
确实，展开每个 $v_a$ 的副本。若入射项为 $u_s\cdot s$，另有 $q$ 条 $s$ 腿，普通球面配对先以系数 $N+q-1$ 消去入射腿，得到与每个 $s$ 腿的直接收缩。补足到 $N+2r-2$ 的差正是 $t$ 腿条数，逐腿留下 $(u_s\cdot s)(t\cdot v_{a,t})$。另一入射项为 $-u_t\cdot t$，相减就是 (4)。

写 $I_{ef}$ 为在不同编号边 $e,f$ 放负号的积分，$I_{ff}$ 表示两号抵消。在无自环的点 $x$，入射腿 $e$ 属于 $x$ 的 $2r$ 条边，另一标记 $f$ 可不接触 $x$。若把 $e,a$ 在 $x$ 处接成一条新边 $[ea]$，按保留另一端的原始方向作点积，则
$$
 (2N+2r-4)I_{ef}+\sum_{a\ni x} I_{af}
             =2\sum_{a\ni x,\ a\ne e} I_{[ea],f}.                    \tag{5}
$$
当 $a=f$ 时右侧也取两号抵消。事实上 $DBu\cdot v_a-Du\cdot v_a$ 等于
$$
 \tfrac12\big[(Du\cdot\phi)(\phi\cdot v_a)
              -(u\cdot\phi)(D\phi\cdot v_a)\big].
$$
若 $f$ 接触 $x$，将其另一端向量先乘 $D$，代入 (4) 即得 (5)。

对共根 $e=ox,f=oy$，在非根端 $x$ 应用 (4)，每一条 $a\ne e$ 的直接项 $I_{[ea],f}$ 仍有共同端点。若能证明每支
$$
                 2I_{[ea],f}+I_{ef}-I_{af}\ge0
$$
便由 (4) 得到该图的两负号非负性。虽然 $B$ 半正定，多次传递会出现不同点的 $B$ 乘积，单点半正定本身不能推出这个逐支结论。
