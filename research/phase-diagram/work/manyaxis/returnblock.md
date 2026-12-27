# 按首次可闭合的段编码开路，积和式的指标门槛降至九比五

**研究推导，待复核。** 接[有向桥权](palmbridge.md)的记号，用[较小公共集的交点界](../../../ising-to-o-n/work/longitudinal-zero/permanent.md#只需比较有交点的两圈)。对 $m=|K|$ 个公共指标，实对称正定逆 M 矩阵 $A$，任意 $\alpha\ge 9m/5$、$\alpha>0$，有
$$
  \boxed{\quad
   p(K+b+c)p(K)-p(K+b)p(K+c)
                             \ge \tfrac1{25}\alpha A_{bc}^2 p(K)^2 .
       \quad}                                                       \tag{1}
$$
核心是下面的开路比较，适用于任意非负有向矩阵，指数因子在有向全序图上可达。式 (1) 允许任意阶的原矩阵及未标记点，固定 $\alpha$ 时仍有公共指标数的上限。

## 给开路添加少量标记

设 $S$ 有 $l$ 个点，$W$ 为对角一、其它元素在 $[0,1]$ 的任意方阵。$p_W$ 用同一 $\alpha$。对每个非空列表 $P=(v_1,\ldots,v_q)$ 要求各点互异，令
$$
   L(P)=\prod_{j<q} W_{v_j v_{j+1}},\qquad
   a(P)=a_{v_1},\qquad 0\le a_i\le1 .
$$
单点时积为一。则
$$
 \begin{split}
   \sum_{P\ne\varnothing}
        a(P)L(P)\frac{p_W(S\setminus P)}{p_W(S)}
     &\le B_S(a):=\sum_{\varnothing\ne U\subseteq S}
                  \alpha^{-|U|}\max_{i\in U}a_i\\
     &\le e^{l/\alpha}\left(1-e^{-\sum_{i\in S}a_i/\alpha}\right).
 \end{split}                                                        \tag{2}
$$
$a(P)$ 也能取末点的权。若允许任意固定数目的有编号开路，内部两两不交，删点集取并，给每条路各自的起点权，则右边可用相应的 $B_S$ 的乘积。若某一编号也允许空路且空路额外权为一，将它的 $B_S$ 换成 $1+B_S$。

先让矩阵元素是零或一。对一条可行的开路，从第一点 $v_i$ 开始，取最大的 $j\ge i$ 使 $v_j\to v_i$ 可行。该段就闭成置换圈，在 $v_i$ 作一枚标记。若还有点，从 $v_{j+1}$ 继续，直到用尽。将各段形成的圈同未用点的原置换合并。每加一个圈多得 $\alpha$，以每枚标记 $\alpha^{-1}$ 恰好抵消。

已标的每个圈沿标记起读可恢复一段。每段末点能去下一段的首点，任何后段的点均不能去此前一段的首点。因此在各段间从末点到首点画有向边，必有唯一拓扑次序。不同路用标记的编号分别读，未标圈就是原来剩余的置换。故编码单射。给定最后的置换，放开每圈至多一枚标记及可还原的限制，用相应标记内的最大权，便得第一式。用转置得末点版本。对完全有序的无环图另加所有自环，$a_i=1$，每个非空子集恰有一条合法路，剩余置换全为自环，故第一式是等号。

一般矩阵把非对角有向边按其元素独立保留。第一式乘回 $p_W(S)$ 后两边每一项的边均无重复，故平均即得。第二式写 $l_t=|\{i:a_i\ge t\}|$，按层积分得到
$$
    B_S(a)=(1+1/\alpha)^l\int_0^1
                        [1-(1+1/\alpha)^{-l_t}]\,dt .
$$
用凹性和 $1+1/\alpha\le e^{1/\alpha}$ 即得。允许在 $l$ 个位置以外再补若干零权位置，右侧只增大。

## 两条路的共同起点

回到 (1)，先设 $A$ 全正且对角一。取 $m\ge1$，令 $x=m/\alpha\le5/9$。按[桥权末段的归纳](palmbridge.md#无几何限制时的改进)，其中的 $P$ 表示 $K+b+c$ 上 $b,c$ 同圈的总权，$B_C$ 是 $K+b$ 上 $b$ 圈等于 $C$ 的总权。若较小公共集上已有非负性，(1) 左侧除以 $p(K)$ 后至少为
$$
            P-\sum_C B_C\sum_{k\in C\cap K} M_k,\qquad
 M_k=\sum_{D\ni c,k}
           \alpha\prod_{ij\in D} A_{ij}
                         \frac{p(K\setminus D)}{p(K)} .
                                                                    \tag{3}
$$
$D$ 在 $K+c$ 上取有向圈。下文不使用旧的无几何门槛。

写 $w_{ij}=A_{ij}A_{jc}/A_{ic}\in[0,1]$。$W=(w_{ij})$ 与 $A$ 对角相似，故 $p_W=p$。设
$$
   \delta_k=\frac1m\sum_{i\in K-k}w_{ki},\qquad
   \rho_k=\frac1m\sum_{i\in K-k}A_{ki}^2,\qquad
   G(r)=1+e^x(1-e^{-xr}).
$$
在 $D$ 上有从 $k$ 到 $c$ 的两条弧，第二条逆向读取。各弧的内点均在 $S=K-k$，两列不交。经过一列 $v_1,\ldots,v_q$ 的弧权除以 $A_{kc}$ 后恰是 $w_{kv_1} L(v_1,\dots,v_q)$，空列给一。故用 (2) 的两路式，再用[删去 $k$ 的费用 (2)](palmbridge.md#一条开路的回代)，
$$
        M_k\le A_{kc}^2 V_k,\qquad
        V_k=\frac{G(\delta_k)^2}{1+x\rho_k}.                         \tag{4}
$$

## 单点与平均的余量

置 $a_k=(V_k-1)_+$。有
$$
            \max_k a_k\le2.05,\qquad
                       \bar a:=m^{-1}\sum_{k\in K}a_k\le1.14 .
                                                                    \tag{5}
$$
首式由 $G(1)^2=e^{2x}$ 得。次式用 $w_{ki}w_{ik}=A_{ki}^2$，故 $\rho_k\le\delta_k\le1$ 及 $\bar\delta\le(1+\bar\rho)/2$。又
$$
      (G(r)^2)'\le c(x):=\frac{x(1+e^x)^2}{2}
$$
由 $G(r)+e^{x(1-r)}=1+e^x$ 可见。因此
$$
     a_k\le\frac{c(x)\delta_k-x\rho_k}{1+x\rho_k}
          \le\frac{2.1\delta_k-y\rho_k}{1+y\rho_k},\qquad y=5/9 .
$$
确实 $c(x)/x$ 不减且 $c(y)<2.1$。最后一项等于
$2.1\delta_k-y\rho_k(1+2.1\delta_k)/(1+y\rho_k)$。所减一项用 $\delta_k\ge\rho_k$，所得 $y r(1+2.1r)/(1+yr)$ 关于 $r$ 凸，故
$$
       \bar a\le 1.05(1+\bar\rho)
                   -\frac{y\bar\rho(1+2.1\bar\rho)}{1+y\bar\rho}
                       \le1.14 .
$$
末步通分后的二次式判别式严格负。

## 用开路的末点吸收余量

记 $P_0$ 为同圈总权 $P$ 中 $b$ 直接指向 $c$ 的部分。在 (3) 中每个 $C,k$ 将 $c$ 插入 $k$ 之后，权的乘数至少为 $A_{kc}^2$，可唯一还原。因此 (3) 至少是
$$
    P_0-\sum_{\substack{b,c\text{ 同圈}\\c\text{ 的前驱 }k\ne b}}
                              a_k\,\text{置换权}.
                                                                    \tag{6}
$$
固定同圈中从 $c$ 到 $b$ 的弧，记 $S$ 为 $K$ 中该弧未用的点。这批置换在 $P_0$ 中的总权是固定弧权乘 $\alpha A_{bc} p(S)$。对 (6) 中的负项除以此数，从 $b$ 回到 $c$ 经过非空列 $v_1,\ldots,v_q$ 时，留下
$$
           a_{v_q} w_{bv_1} L(v_1,\ldots,v_q)
                         \,p(S\setminus\{v_1,\ldots,v_q\})/p(S).
$$
舍掉 $w_{bv_1}\le1$，按 (2) 的末点式与 (5)，对所有非空列求和至多
$$
          2.05\, e^x [1-e^{-x\bar a/2.05}]<0.96 .
$$
所用小数可由 $e^{5/9}<1.744$ 和 $e^{-(5/9)(1.14/2.05)}>0.733$ 核对。故 (6) 至少是 $P_0/25$。保留 $b,c$ 成二圈有 $P_0\ge\alpha A_{bc}^2 p(K)$。$m=0$ 时直接成立，归纳结束。最后用对角合同和连续性回到原矩阵。

(2) 的空路版本只需一个有序无环图即可能随 $l/\alpha$ 指数增长。在逆 M 的桥权下还能否对 (3) 中的实际差而非交点上界编码，仍待研究。
