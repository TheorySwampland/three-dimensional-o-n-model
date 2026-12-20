# 一条轴线上的相邻标架

取[长键响应](response.md)中的三维模型与记号，$N\ge3$。在一条坐标轴线上，按格点次序记自旋为 $s_i$。将 $s_i,\ldots,s_{i+N-1}$ 依次 Gram–Schmidt 正交化，所得列标架为 $Q_i\in O(N)$。只报告
$$
                         A_i=Q_i^{\mathsf T}Q_{i+1}.
$$
每份报告仅用连续 $N+1$ 个自旋的内积，且对所有自旋的同时正交变换不变。有限组自旋的分布相对于球面乘积测度绝对连续，故几乎必然所有标架都存在。异常集合上可将报告定义为单位矩阵。

令 $\mathcal W_n(\beta,h)$ 为正场 $\nu_{\beta,h}$ 和零场 $\pi_\beta$ 在报告 $A_0,\ldots,A_{n-1}$ 上的两种律之间的每点一阶 Wasserstein 距离，亦即在所有耦合中取
$$
            \inf\ \frac1n\mathbb E\sum_{i=0}^{n-1}
                          \|A_i-\widetilde A_i\|_{\rm op}.
$$
记 $\mathcal W=\sup_n\mathcal W_n$，常量上界为二。用不交小段限制任意长段耦合，$n\mathcal W_n$ 超可加，故 $\mathcal W=\lim_n\mathcal W_n$。

## 判据

若 $0<a<\beta_*<b<\beta_{\rm ord}$，则存在同一列 $h_j\downarrow0$ 和 $\beta_j\in(a,b)$，使 $d_j=D_{\beta_j,h_j}(1)$ 严格为正且趋于零，并对每个 $\alpha<1$ 都有
$$
 \boxed{\qquad
    \frac{\mathcal W(\beta_j,h_j)}
         {d_j^{2/3}\log^\alpha(2/d_j)}\longrightarrow\infty .
 \qquad}                                                         \tag{1}
$$
分子可只用一段长度 $n_j$ 的报告，满足 $n_j d_j\to0$。该段上的两个报告律之间总变差距离至少为 $1/2$，即使只看这份内部不变的记录也如此。由此，只要能在上述类型的温区内对 $D(1)>0$ 的小场证明
$$
 \mathcal W\le C D(1)^{2/3}\log^\alpha(2/D(1))
             \quad\text{对某个 }\alpha<1,
$$
就能推出 $\beta_*=\beta_{\rm ord}$。还可限定在下面的压强最大点和场强纪录上。本页证明必要条件，尚未得到所需运输上界。

## 一　选压强纪录

令
$$
 F(h)=\max_{a\le t\le b}(b-t)^{3/4}P_t(h),\qquad
 U(h)=F(h)^{4/3}/h^2,\qquad 0<h\le1 .
$$
由[场的积分估计](field.md#不可和时的积分下界)，$U(h)\to\infty$，且 $\int_0^1 U(h)^{-1-\epsilon}\,dh/h<\infty$ 对任意 $\epsilon>0$ 成立。因此可以选 $h_j\downarrow0$ 使
$$
 U(h_j)=\max_{h_j\le t\le1}U(t),\qquad
 \frac{U(h_j)}{\log^\alpha(2/h_j)}\longrightarrow\infty
                         \quad(\alpha<1).                          \tag{2}
$$
事实上任意 $0<\alpha<1$ 的比值都不能在零点附近有界，否则取 $\alpha(1+\epsilon)<1$ 与积分矛盾。先对递增至一的指数作对角选择，再把选定场强换为它至一之间的最大点，比值只会增加。由于最大值趋于无穷，新的场强仍趋于零，再取递降子列即可。

以下省略 $j$，在 $h=h_j$ 取 $F$ 的任一最大点 $\beta$，记 $P=P_\beta(h), M=M_\beta(h)$。写
$$
 v=b-\beta,\qquad U=U(h),\qquad B=U/v=P^{4/3}/h^2.
$$
由[温度选择](response.md#选逆温度)，小场时最大点在内部，因此
$$
 d=D(1)=P/(4v)>0,\qquad P\le h M\le2P,\qquad
 P_\beta(t)\le B^{3/4}t^{3/2}\quad(t\ge h).                          \tag{3}
$$
对 $h\le t\le1$ 用 (2)，更大场强用 $P_\beta(t)\le t$ 及 $B\ge1$。此外 $P\le h$ 给
$$
        1\le B\le h^{-2/3},\qquad
 c h^{3/2}\le d=\frac{P^{7/3}}{4Uh^2}\le C h^{1/3}.
                                                                    \tag{4}
$$
下界用 $v\le b-a$ 和 $U\ge1$。有 $M\to0$，否则选取逆温聚点便与该点零场平移不变态的唯一性和无磁化矛盾。

## 二　轴线方差只需付 $\log(2+B)$

对零场点积核 $G$ 和正场任一横向轴的二点核 $K$，都写 $T$ 代替所取的核，置 $Y_l=\sum_{|x|_\infty\le l}T(x)$。对任何固定常数 $C_*>0$，
$$
             \sum_{k=0}^{\lfloor C_* h^{-2}\rfloor} T(k e_1)
                            \le C\log(2+B).                         \tag{5}
$$
证明先用上一页的[块比较 (4)](response.md#正场尺度外的所有长键)与[轴向平均](chord.md#一轴向读数和标签链)，得到
$$
 T(l e_1)\le C Y_l/l^3,\qquad Y_L/L^2\le C Y_l/l^2
                                      \quad(L\ge l\ge1).
$$
正场轴向读数仍满足这些比较，因为横向自旋均值为零，正场纯态的空间反射与统一块混合不变，见[正场下的块比较](../embedding/uniform.md#从零长波到零动量)。两种核均非负。特别有 $T(l e_1)\le C/l$。

当 $l\le c h^{-1/3}$，还有
$$
                             Y_l\le C B l .                         \tag{6}
$$
对 $G$ 用[有限盒压力比较 (1)](field.md#盒子比较)。对 $K$，同样的比较变为
$$
 P_\beta\big(\sqrt{h^2+t^2}\big)-P_\beta(h)
          \ge c l^{-3}\log(1+c t^2l^3Y_l).
$$
确实，在 $X$ 轴的 $h$ 场中，另加 $Y$ 轴齐次场 $t$。固定 $|Y_i|$ 后，$Y$ 的符号仍是零场 Ising。所用的四次矩界也保持。取另一个横轴 $Z$，用[单侧荷矩 (1)](../phase-diagram/slot.md)控制同一盒子的 $\sum(Y_i+\mathrm iZ_i)$ 的模四次矩，再用横向旋转，得实轴盒子和的四次矩至多为其方差平方的三倍。这里 $N=3$ 时恰够用。条件 Jensen、Griffiths 和平铺的步骤均相同。最后场强由内部旋转合并。

在两种比较中取 $t=(l^3Y_l)^{-1/2}$。由 $Y_l\le(2l+1)^3$，选 $c$ 充分小便有 $t\ge h$。左侧至多 $C B^{3/4}t^{3/2}$，右侧至少为 $c'l^{-3}$，即得 (6)。

记 $l_0=\lfloor c h^{-1/3}\rfloor$。若 $B\ge h^{-1/6}$，用 $C/k$ 直接给出 (5)。否则在 $1\le k\le l_0$ 求和 $\min(C/k,CB/k^2)$，其和为 $O(\log(2+B))$。余下 $k$ 用 $T(k e_1)\le C B/(l_0 k)$，总和有界。这证明 (5)。仅用两端的粗 $1/k$ 界，损失会是 $\log(1/h)$，在这里需要保留两者的区别。

## 三　由相邻标架恢复部分和

记 $L_B=\log(2+B)$。取
$$
           n=\left\lceil C_1 L_B/M^2\right\rceil
$$
并先固定充分大的 $C_1$。由 (3)–(4)，$M^2\ge B^{3/2}h$，故 $n\le C_* h^{-2}$，在小场下可取 $C_*=1$。

在正场，由 $|H|\le K$ 的纵横支配和 (5)，长度 $n$ 的轴线纵向和的方差至多 $C n L_B$。于是取 $C_1$ 充分大后，至少以 $3/4$ 的概率，轴线上自旋向量总和的模至少为 $3n M/4$。

在零场，有
$$
   \mathbb E_{\pi_\beta}\max_{1\le m\le n}
                   \left|\sum_{i=0}^{m-1}s_i\right|^2
                          \le C n L_B .                            \tag{7}
$$
事实上每个长度 $l\le2n$ 的区间单轴自旋和由[零场次高斯估计](../continuity/endpoint.md#方差单位和场)和 (5) 有次高斯方差参数 $C l L_B$。将 $n$ 扩至上方最近的二次幂，仍可用 (5)，必要时取 $C_*=2$。第 $j$ 次二分给出 $2^j$ 个区间，其向量和最大模的二阶范数至多 $C\sqrt{n L_B(1+j)2^{-j}}$，对每个分量用并集尾界再求和即可。任一前缀由每级至多一个区间拼成，故按级加二阶范数得 (7)。增大 $C_1$ 后，至少以 $3/4$ 的概率，全部前缀和的模都至多 $n M/4$。

令 $e$ 为标架坐标中的第一个单位向量。由 $s_i=Q_i e$，对任一份报告设 $U_0=I$，$U_i=A_0\cdots A_{i-1}$，则 $U_i e=Q_0^{\mathsf T}s_i$。所以前两段所用的模全由报告确定，证明了总变差的下界。现在把零场报告与正场报告按任意方式耦合，分别写 $U_i,\widetilde U_i$，并令 $W_i=\widetilde U_i U_i^{\mathsf T}$。有
$$
 \|W_{i+1}-W_i\|_{\rm op}=\|\widetilde A_i-A_i\|_{\rm op}.
$$
将 $\sum_{i<n}\widetilde U_i e=\sum_{i<n}W_i U_i e$ 分部求和，
$$
 \left|\sum_{i<n}\widetilde U_i e\right|
 \le\left(1+\sum_{i<n}\|\widetilde A_i-A_i\|_{\rm op}\right)
       \max_{m\le n}\left|\sum_{i<m}U_i e\right|.
$$
两项概率至少 $3/4$ 的事件同时成立的概率至少为 $1/2$，此时括号中的和至少为二。因此
$$
              \mathcal W\ge\mathcal W_n\ge1/n\ge c M^2/L_B .       \tag{8}
$$

## 四　与单键平均响应比较

用 $M\ge P/h$、$d=P/(4v)$ 及 $B=U/v$，
$$
 \frac{\mathcal W_n}{d^{2/3}}
    \ge c\frac{P^{4/3}v^{2/3}}{h^2\log(2+B)}
    =c\frac{U v^{-1/3}}{\log(2+U/v)}
    \ge c'\frac{U}{\log(2+U)} .
$$
最后一步对 $0<v\le b-a$ 一致，因为 $v^{1/3}\log(2+U/v)\le C\log(2+U)$。由 (2) 与 (4) 得 (1)，处理 $\alpha<1$ 时可先在 (2) 取严格介于 $\max(\alpha,0)$ 和一之间的指数。又 $n d^{2/3}$ 由上面的 $M^2/L_B$ 下界对应的数值估计趋零，故 $nd\to0$。

这一检验只比较一条线上固定长度窗口的联合报告。单独知道每个窗口的边缘差趋于零，并不足以控制这里的平均运输代价。
