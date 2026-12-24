# 以三分之二次幂为中间半径

研究推导，待复核。以下保持[连续插边](star.md#适用范围)的全部假设。用[离开原点的响应](off.md)中的 $R,D,\Delta^v$ 及[双窗口](weak.md)的 $W_i^{pq},B_{ij}^{pq},\lambda_i^{pq},E_{pq}$。取
$$
       H=n^{5/6},\qquad P=n^{2/3},\qquad S=\sqrt n,\qquad
               r=\lfloor cH/\log^5(2N)\rfloor .
$$
在所有需要光滑平均处可以固定使用足够多阶的差分，例如二百阶。只在 $P\ll r$ 的范围讨论，其余 $n$ 在固定对数幂以内。

## 初步响应

[离开原点的响应 (1)–(2)](off.md#结论)可用这里的新 $H,P$。即对内区的单源及偏移 $|v|\le CP$ 的两源差有
$$
 \begin{aligned}
 |D_i|&\lesssim_*\langle i\rangle^{-2}+P^{-2},&
 |R_{ij}|&\lesssim_*\langle i\rangle^{-1}+\langle j\rangle^{-1}+P^{-1},\\
 |\Delta^vD_i|&\lesssim_* P^{-2}+|v|^2/(H^2\langle i\rangle^2),\\
 |\Delta^vR_{ij}|&\lesssim_*P^{-1}+
    \frac{|v|^2+\langle i-j\rangle^2}{H^2}
                    \left(\langle i\rangle^{-1}+\langle j\rangle^{-1}\right)
                                           \qquad(i,j\in Q_{CP}).
 \end{aligned}                                                       \tag{1}
$$
最后一个限制只用于最后一式。

给出同一论证中改变的各步。先用[第一遍测试](off.md#第一遍测试)，其 (3) 仍成立，因为 $H\le n$，且在 $Q_{C S}$ 的 (4) 右侧现在变为
$$
 O_*(H^{-1}+n^{-1}+H^2/n^2+S/n+(S^2+|v|^2)/H^2)
                                                    =O_*(n^{-1/3}).
$$

在[第二遍测试](off.md#对角读数的第二遍)中要求 $\sum T^z\mathcal E=O_*(n^{-1/3})$。距 $z$ 至多 $C S$ 的部分直接照该文，粗余项为
$O_*(n^{-1/3}+S^{-1}+S/n)$。这里 $\Delta^vD_i$ 中的附加峰系数 $|v|^2/H^2$ 至多 $C n^{-1/3}$，在内圈与行和卷积得到一次倒数，在外圈只再费对数。偏移 $v+j$ 仍至多 $C'P$。外层则要更新单源估计。对尺度 $s\le C r$ 的任意双窗口 $\rho$，有
$$
     |\sum\rho E|\lesssim_* s^{-2}+1/(s\sqrt n)+1/(N\sqrt s).
                                                                    \tag{2}
$$
事实上以旧单源界 $|D_i|\lesssim_*\langle i\rangle^{-2}+1/n$、
$|R_{ij}|\lesssim_*\langle i\rangle^{-1}+\langle j\rangle^{-1}+1/\sqrt n$ 作[偏移测试](move.md#偏移后的三点积)，半径 $s$。在该文的
$\mathcal W_v=\sum\rho(p,q)W_{p+v}^{pq}$ 上，令
$A=s^{-1}+n^{-1/2}$，$B=s^{-2}+1/(s\sqrt n)+1/(N\sqrt s)$。除 $i=p$ 行及换核外，分部、原点行及 $i=q$ 行只需 $O_*(s^{-2})$。$D_i A^{pq}_{ij}$ 花费 $O_*((s^{-2}+n^{-1})/\sqrt s)$，$\lambda_i^{pq}R_{ij}$ 由[单边加强](star.md#加强单边的余项)花费 $O_*(A(s^{-1}+N^{-1}))$，高阶项仍只需 $O_*(1/(N\sqrt s))$。这些均在 $O_*(B)$ 内。$i=p$ 行的粗界为 $O_*(A K(v))$，其中 $K(v)=\langle v\rangle^{-2}$。

换核仍是[移动内测试 (4)](move.md#偏移后的三点积)的卷积 $M_s*\mathcal W$，$|M_s(w)|\lesssim_* K(w)\mathbf1_{|w|\le Cs}/N$。其无穷范数算子界 $O_*(s/N)$，作用于 $K$ 后仅为 $O_*(1/N)$，所以迭代十二次得 $|\mathcal W_v|\lesssim_* B+A K(v)$，最后只用粗界。回到 $v=0$ 按[两行抵消](weak.md#两行接触与主项抵消)，平移误差 $O_*(s^{-2})$，二点及截距误差 $O_*((s^{-1}+N^{-1})A)$，行上 $B^{pj}_{pq}/N$ 先展宽原点及 $q$ 再估为 $O_*(1/(N\sqrt s))$。这就给出 (2)。

因而外层的测试费用至多
$$
     O_*(1/S+1/\sqrt n+\sqrt H/N)=O_*(n^{-1/2}).
$$
这里到 $z$ 的较大距离为 $l\ge S$、间距为 $s$ 的层质量 $O(s^2/l)$。内外合计再除以 $N$ 即为 $O_*(P^{-2})$。分部和原点源保持原证明的界。换核不再只代回一次，直接迭代 $M_r$。单源时在离开原点大常数倍 $S$ 的位置用了第二遍，其余位置旧界已为 $O_*(K)$，故全内区可用 $O_*(P^{-2}+K)$ 加上同一卷积。要保留 $P^{-2}$，此处用
$$
    \sum_w K(w)K(z-w)\lesssim \langle z\rangle^{-1},\qquad
    1/(N\langle z\rangle)\lesssim K(z)+N^{-2}.
$$
更明确地，在 $|z|\lesssim H$ 内第二个卷积项至多 $C H K(z)/N$，故常数和峰都在固定次数迭代下受控。对差的峰再乘系数 $|v|^2/H^2$ 即可。得到 (1) 关于 $D$ 的两式。

最后仍用[半径 $P$ 的六维反演](off.md#半径-p-的六维反演)，粗双窗口对误差给出 $O_*(1/n+P^2/n^2)=O_*(1/P)$。原点行和 $D_i$ 乘二点的求和只要求 $P\le H$。这证明 (1)。

## 高阶项的两种求和

固定 $1\le s\le C r$ 及尺度 $s$ 的外权 $\rho(p,q)$，两窗间距不超过 $Cs$。内测试为中心 $p+v$、半径 $h$ 的对角测试，取
$$
    h=s \quad(s\ge P),\qquad h=(sP^2)^{1/3}\quad(s\le P).
$$
记 $t$ 为 $i,j$ 到 $p+v$ 的较大距离，$d$ 为 $i,j$ 的间距，仍加一作光滑二进层。层质量 $O(d^2/t)$。在[三点积方程](response.md#两次求导)中，除接触行外的 $N^{-1}$ 倍项是
$$
 N^{-1}\left((1-\delta)F_{A+Q}(i,j)-H_{A+Q+(i,j)}(i)\right),
 \qquad A=(0,a),\quad Q=(p,q).
$$
证明经内外测试后这两项在单源时均为
$$
                              O_*(1/(sP)).                           \tag{3}
$$

先将 $0$ 变成尺度 $s$ 的光滑窗口 $o$，用[光滑展宽](broad.md#近标签的光滑展宽)。这一步在固定 $v$ 后可行，因为测试只涉及相对位置。以 $d,d,\min(t,s),s,s$ 分别分格 $i,j,p,q,o$，按[矩形计算](weak.md#矩形测试的计算)分离。对 $p$ 的差分可除以 $t$，即同时平移两个活动指标的差分；对 $i,j$ 各除以 $d$。分格的总费用仍按层质量计。若 $t>s$，保留 $p$ 在其 $s$ 窗中，允许 $i$ 在尺度 $t$ 的盒中变动。为用[活动星 (5)](star.md#活动端与星中心一起移动)，将 $i,j$ 留在外面，其余权看作独立插入端平均。取 $W=C\max(s,t)$，得两项乘层质量后的上界
$$
 \lesssim_* \frac{d^2}{Nt}\, d^{-9/10}
               \frac{\sqrt{\max(s,t)}}{s\sqrt{\min(s,t)}} .
                                                                    \tag{4}
$$
对 $F$ 甚至可将 $d^{-9/10}$ 换为 $d^{-1}$。

当 $t>s$ 时只可能有 $s\lesssim P$，(4) 至多
$O_*(h^{3/5}/(N s^{3/2}))$，由 $P h^{3/5}\le n\sqrt s$ 得到 (3)。当 $t\le s$ 时只须付 $O_*(t^{-2/5}/(N\sqrt s))$，若 $s\le P$ 已经足够。

剩下 $s\ge P$，令 $X=P\sqrt s/n$，故 $1\le X\lesssim n^{1/12}$。$t\ge X^{5/2}$ 时上述费用已有 (3)。$t\le X^{5/2}$ 时改用[一条远边和两个宽窗 (1)](broad.md#结论)，不取 $p,i,j$ 的展宽增益，只需
$$
         O_*\left(\frac{t n^{-3/10}}{N\sqrt s}\right)
                                                \lesssim_*1/(sP),
$$
因为 $tX\le X^{7/2}\lesssim n^{7/24}\le n^{3/10}$。这证明 (3)。同理，$i=p$ 行的 $N^{-1}B^{pj}_{pq}$ 也可按 $o,q$ 两宽窗用同一估计并直接求行绝对和，给出 $O_*(1/(sP))$。$s<P$ 时这行只用两宽窗原先的 $O_*(1/(N\sqrt s))$ 即可。

## 两窗结果

在 (3) 相同的条件下，用 $\Delta=\Delta^0$，有
$$
   \boxed{\qquad
      |\sum\rho(p,q)\Delta E_{pq}|\lesssim_*1/(sP),\qquad
      |\Delta D_z|\lesssim_* H^{-2}.
   \qquad}                                                          \tag{5}
$$
第一式在 $s\ge P$ 也可取单源。

大窗 $s\ge P$ 用[偏移测试及两行抵消](move.md#较大的两窗)，$A=s^{-1}+P^{-1},\ B=s^{-2}+(sP)^{-1}$。该文各项中只需在 $\lambda$ 的定位界改用[加强的余项](star.md#加强单边的余项)，并将 $O_*(1/(N\sqrt s))$ 的高阶费用全部改用 (3)。其余仅要求 $\sqrt s\lesssim P$ 及 $s\le N$，迭代换核十二次。这样得到单源结论。

小窗 $s\le P$ 有一项额外的限制。用半径 $h=(sP^2)^{1/3}$ 时，若换核直接用单源的偏移上界，会出现 $h/(N s^2)$，小 $s$ 时不够。故这次对差作偏移估计。置
$$
 \mathcal V_v=\sum\rho(p,q)\Delta W_{p+v}^{pq},\quad
           B=1/(sP),\qquad A=P^{-1}+s^2/H^2 .
$$
先在 $|v|\le C h$ 得到
$$
                   |\mathcal V_v|\lesssim_* B+A K(v).               \tag{6}
$$
用中心 $p+v$、半径 $h$ 的内测试。若两窗近原点，在 $Q_{C'P}$ 内使用 (1)；若离原点足够远，则所有作用指标离原点至少 $P$，单源的两式就给出以下所需估计
$$
       |\Delta D_i|\lesssim_* P^{-2},\qquad
       |\Delta R_{ij}|\lesssim_* P^{-1}+\langle i-j\rangle^2/H^2 .
$$
以下沿用[较小的两窗](move.md#较小的两窗)的求和，列出各处的尺度。

* 分部代价 $O_*(h^{-3/2}s^{-1/2})=O_*(B)$，$N^{-1}$ 倍高阶项用 (3)。$\Delta D_i A^{pq}_{ij}$ 用 $p,q,j$ 在 $\min(t,s),s,d$ 的平均，费用至多 $O_*(P^{-2}\sqrt{h/s})=O_*(B)$。
* 对 $\lambda_i^{pq}\Delta R_{ij}$，$t\le s$ 时按[单边加强](star.md#加强单边的余项)花费
    $$
       \lesssim_*
       \left(\frac1{st}+\frac1N\sqrt{\frac ts}\right)
                                  (P^{-1}+t^2/H^2).
    $$
    $t\ge s$ 时将根号放大为 $t/s$，因为两个峰还在 $i$ 的尺度 $t$ 盒上取平均。此盒的任意固定平移不改变上界。两式均 $\lesssim_*B$，用到 $t\lesssim P$ 及 $P^4=n H^2$。
* $i=0$ 的行只可能在两窗都在 $Q_{C'P}$ 时出现。用 (1) 的 $\Delta^j R_{p-j,q-j}$，至多付 $O_*(A+\langle j\rangle^2/H^2)$。零行的绝对和为 $O(K(p+v))$，关于 $j$ 的二次矩为 $O_*(1)$，故花费 $O_*(A/s^2+H^{-2})$。$i=q$ 行同理使用关于 $j-q$ 的矩以及 $K(p+v-q)$。这两行上额外的 $N^{-1}$ 倍项用粗界即够。
* $i=p$ 行关于 $j-p$ 仍有同样二次矩。绝对和为 $O(K(v))$，各响应差至多 $O_*(A+\langle j-p\rangle^2/H^2)$。得到 $O_*(A K(v)+H^{-2})$。

余下为 $M_h*\mathcal V$。迭代时 $h/N\lesssim n^{-1/3}$ 且
$A/N\lesssim B$，后者再次由 $P^4=n H^2$。扩大 $C$ 以容纳十二次卷积即可得到 (6)。特别在 $v=0$ 换核费用为 $O_*((hB+A)/N)=O_*(B)$。

现在仅 $i=p$ 行要恢复抵消。令 $w=j-p$。对 $\Delta R_{qj}$ 换为 $\Delta R_{qp}$，在 $|w|\le s$ 时把偶差分移给 $\rho$，否则直接用 $O_*(A+\langle w\rangle^2/H^2)$ 乘行尾。代价 $O_*(A/s^2+H^{-2})$。对 $g(p-q)\Delta R_{pj}$ 用 $q$ 平均及 $w$ 的二次矩，代价 $O_*(1/(sP)+1/(sH^2))$。其余主项行和与 $1-\delta$ 的误差乘 $\sum\rho\Delta R_{pq}$ 为 $O_*((h^{-2}+1/N)/s)$，因 $h^2\ge P$ 即够。$\mathbf1_{p=0}\Delta R_{pq}$ 至多付 $O_*(A/s^3)$。至此得到 (5) 第一式。

按[回到对角](move.md#回到对角)以尺度 $r$ 测试两源之差。误差至多 $O_*(1/(nP))=O_*(H^{-2})$，原点行和分部费用同阶。仍迭代十二次消去 $M_r$，得到 (5) 第二式。
