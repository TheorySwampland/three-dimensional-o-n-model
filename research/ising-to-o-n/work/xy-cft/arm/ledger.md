# 任意选层的打包不等式给母尺度的双向选择

**研究推导，待复核。** 取严格递增的正整数 $m_1,m_2,\dots$，其值域有正下密度。设 $w_n>0$，有常数 $C\ge1$、$0<q<1$，使每个 $n\ge1$ 及任意 $I\subseteq\{1,\dots,n-1\}$ 都满足
$$
 \boxed{\qquad
       w_n^{-1}\le C\left(q^{|I|}+
                   \sum_{j\in I} q^{\#\{k\in I:k>j\}}w_j^{-1}\right).
 \qquad}                                                            \tag{1}
$$
见[相遇的层费用 (1)](../endpoint/cost.md)。此式自然来自[任意选层的标记时间下尾](joint.md)与[首个共同好格](../endpoint/packing.md#首个共同好格的计数)的计数法。本页先给纯序列结论，再用于三维自由 XY 的
$w_n=2^{3m_n} b_{2^{m_n}}^2$。

## 将所有子集同时计入

置 $a_j=1/w_j$，$L_0=1$，对 $j\ge1$ 递推
$$
        L_j=\min\{L_{j-1},\ a_j+qL_{j-1}\},\qquad h_j=-\log L_j .
$$
则 $L_j$ 恰为 (1) 括号内取 $I\subseteq\{1,\ldots,j\}$ 的最小值。确实只要按是否选择最后一个位置分组，选时此前的全部项多乘一次 $q$。因而
$$
     0\le h_j-h_{j-1}\le-\log q,\qquad
      w_j\ge e^{h_{j-1}}/C\ge q e^{h_j}/C .                          \tag{2}
$$

保留集合
$$
       \mathcal P=\{j:a_j\ge(1-q)L_{j-1}/2\}.
$$
若 $j\notin\mathcal P$，则 $h_j-h_{j-1}\ge \kappa:=\log(2/(1+q))>0$。若 $j\in\mathcal P$，则 $w_j\le 2e^{h_j}/(1-q)$。所以
$$
    \boxed{\qquad
      \#((l,n]\setminus\mathcal P)\le (h_n-h_l)/\kappa,\qquad
      w_j\asymp e^{h_j}\quad(j\in\mathcal P).
    \qquad}                                                        \tag{3}
$$
特别对保留的 $j$ 及任一 $k\ge j$，有 $w_k\gtrsim w_j$。这个常数与间隔无关。每次越过保留上界，费用永久记入非降的 $h$。

## 一个增长很小的前缀

设某列 $N\to\infty$ 有
$$
                  \max_{j\le N}\log_+ w_j=o(N).
$$
则 $h_N=o(N)$。可选 $\epsilon_N\downarrow0$ 使 $h_N/\epsilon_N=o(N)$，记 $C_m=\sup_j m_j/j<\infty$，固定 $0<\alpha<1/(4C_m)$，并取大常数 $C_0$。存在 $c>0$，每个这种充分大的 $N$ 都有至少 $cN$ 个
$n\in\mathcal P\cap[\alpha N,2\alpha N]$，满足
$$
 \boxed{\begin{aligned}
    |m_j-m_n|&\le C_0|j-n|,\\
    |h_j-h_n|&\le\epsilon_N |j-n|
                                   &&(1\le j\le N).
 \end{aligned}}                                                     \tag{4}
$$
两式同时成立，且 $\alpha N\le m_n\le N/2$。

事实上任意非降序列 $u_j$、门槛 $t>0$，存在 $l<n$ 使 $u_n-u_l>t(n-l)$ 的 $n$ 至多有 $(u_N-u_1)/t$ 个。从最右这样的 $n$ 取一段见证区间 $(l,n]$，跳过整段继续即可。另一侧同理。对 $h$ 应用两次，失败总数 $o(N)$。对 $m$ 用 $m_N=O(N)$，取 $C_0$ 足够大，失败总数至多 $\alpha N/4$。最后由 (3) 去掉至多 $h_N/\kappa$ 个点，得到 (4)。

取任一这样的 $n$。对**所有** $1\le l<n$ 有
$$
       w_n/w_{n-l}\le C' e^{\epsilon_N l}.
$$
若还要求反向比较，只在 $\mathcal P$ 中向前查找。令 $n_0=n>n_1>\dots>n_J$ 为 $[1,n]\cap\mathcal P$ 的降序列表。则 $J\gtrsim N$，对所有 $1\le l\le J$，
$$
  \boxed{\begin{aligned}
     l\le n-n_l&\le 2l,\qquad l\le m_n-m_{n_l}\le2C_0l,\\
              c'&\le w_n/w_{n_l}\le C'e^{2\epsilon_N l}.
  \end{aligned}}                                                     \tag{5}
$$
因为 $(n_l,n]$ 中被去掉的至多是 $\epsilon_N(n-n_l)/\kappa$ 个。对每个固定 $l$，最终 $n_l=n-l$，且两侧常数统一于所有这样的固定 $l$。朝更大编号亦有 (4)、(5) 的相应版本，把比值换为 $w_{n_l}/w_n$。

## 二荷和的下增长反设

在原格用
$$
      Y_R=\sum_{x\in Q_R}\langle z_0^2\bar z_x^2\rangle,
            \qquad w_j=2^{3m_j}b_{2^{m_j}}^2 .
$$
若 $\liminf_{R\to\infty}\log Y_R/\log R=0$，取实现下极限的任意半径列，令 $N$ 为 $2^{m_N}\le R$ 的最大编号。则 $N\asymp\log R$。由[壳上的位置比较](../virial/charge.md#对数密度)，$w_j\le C Y_R$ 对所有 $j\le N$ 成立，故满足上节前缀条件。特别地，在 (1) 下每个这样的前缀均可选出 (4)、(5) 的母尺度。

若把 $2^{m_{n_l}}$ 所在的一组有限多个二进半径全都计入，并且组宽有统一上界、各半径是真二荷合格纪录，则由固定倍率比较，该组内的 $r^3 b_r^2$ 与 $w_{n_l}$ 一致可比。在首个共同好级的求和中，开始位置向内移动固定 $m$ 组后，(5) 给出对任意固定 $c_1>0$ 的
$$
      \limsup_N\sum_{l=m}^J e^{-c_1(l-m)}\frac{w_n}{w_{n_l}}
                             \le \frac{C'}{1-e^{-c_1}} .
$$
此处上界与 $m$ 无关。直接用 $e^{2\epsilon_N m}$ 乘公比 $e^{-c_1+2\epsilon_N}$ 的几何和即可。

## 每个长度都选到近处与更近处

再固定 $1<a<b<\infty$。下文距离以二进**指数**计。令
$$
          \mathcal A=\{m_j:1\le j\le N,\ j\in\mathcal P\}.
$$
在 (4) 的母根中仍可留下至少 $cN$ 个，常数可变，并可预先去掉任意 $o(N)$ 个候选根。对每个留下的 $n$，置 $x=m_n$。有 $\alpha_1,c_1>0$ 和 $L_0<\infty$，使对所有 $L_0\le L\le\alpha_1 N$ 同时有
$$
 \boxed{\quad
  \#\{y\in\mathcal A\cap[x-L,x):
      \exists z\in\mathcal A,\quad
               a(x-y)\le x-z\le b(x-y)\}\ \ge c_1 L .
 \quad}                                                             \tag{6}
$$
可取 $a,b$ 在任意指定开区间内部。因此 $y,z$ 各自可再偏移有界个指数，只须将 $L_0$ 取大并只留 $x-y$ 超过固定门槛者。亦可预定有限多个区间，要求每枚 $y$ 对每个区间都有相应的 $z$。

为证，先由 (5) 得到对每个 (4) 中的根 $n$，有固定 $\gamma,\alpha_2>0$ 及 $D_0<\infty$，
$$
              \#(\mathcal A\cap[x-D,x))\ge\gamma D
                       \qquad(D_0\le D\le\alpha_2 N).             \tag{7}
$$
取前 $\lfloor D/(2C_0)\rfloor$ 枚保留指标即可。把 $[0,m_N]\setminus\mathcal A$ 的各个实区间记为 $I$，端点可加到闭包上。

若 $d=x-y>0$ 且 $[x-bd,x-ad]$ 无可取点，取 $\alpha_1\le\min(\alpha,\alpha_2)/(2b)$，则该段在一枚 $I$ 中。这时 $|I|\ge(b-a)d$，并且 $x$ 在其右端点以右至多 $a |I|/(b-a)$ 处。对每个 $I$，这样的候选 $x$ 至多有 $C_{a,b}|I|$ 个，因为不同根至少相距一，间隙长度也至少为一。对所有 $I$ 求和至多为 $C_{a,b}m_N=O(N)$。因此可留下正比例的候选根，使各自只涉及固定数目 $K$ 的这种间隙。对多个区间预先把各自次数相加即可。

同一个 $I$ 阻碍的 $d$ 中，最小与最大者为 $d_1,d_2$。若 $bd_2\ge D_0$，则 $[x-bd_2,x-ad_1]$ 中没有任何可取点，故 (7) 给出 $\gamma b d_2\le a d_1+1$。因 $d_1\ge1$，每个间隙只会阻碍倍率至多 $C_2$ 的一段距离。

取 $0<\gamma_0<\gamma/4$。在每个充分大的 $D\le\alpha_2N$，$\gamma_0 D\le x-y\le D$ 内有至少 $\gamma D/2$ 枚 $y$。对所给 $L$ 取
$$
           D=L,\ L/J_0,\dots,L/J_0^K,
                         \qquad J_0>2C_2/\gamma_0 .
$$
每个间隙至多妨碍其中一段。至少一整段内的 $y$ 全部可用，故 $L_0$ 充分大时得到 (6)。

## 迟返所用的两个小半径

取[普通二点双边比较 (2)](../axis/marked.md#纪录上普通二点的双边比较)中的 $\tau$，在 (6) 选
$$
             3/2<a<b<2,\qquad b(1/2-\tau)<3/4 .
$$
令 $R=2^x$，按上述 $y$ 递减列出 $s_l=2^y$，每个 $s_l$ 取相应的 $t_l=2^z$。所列至少有 $c'N$ 组，且
$$
    l\le\log_2(R/s_l)\le C' l,\qquad
      a\le\frac{\log(R/t_l)}{\log(R/s_l)}\le b .
$$
由 (2)–(4)，对 $r=s_l,t_l$ 同时有
$$
             c'\le \frac{R^3 b_R^2}{r^3 b_r^2}
                                  \le C' e^{C'\epsilon_N l}.
$$
确实 $x-z\le b(x-y)\le C l$ 控制两个保留指标到母根的编号差。若预先要求每个 $s_l$ 所在的一组半径都允许有界偏移，按 (6) 所述向内缩小 $(a,b)$ 并舍去开头固定多组即可，半径在合格纪录上时荷比上界随之保留。若需要 $s_l,t_l\ge\sqrt R$，在 (6) 再减小 $\alpha_1$ 即可。这个选择不给未取指标的历史二荷最大值上界。
