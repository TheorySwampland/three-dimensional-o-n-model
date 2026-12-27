# 混合距离仅给一个矩时的次数运算

**研究推导，待复核。** 固定[驻定端割线 (1)](pivot.md#距离和结论)的假设及 $1<\rho<\infty,\ a\ge4$。在两端要求[共同补读和势的高矩](../joining/order.md)。$p=p_t$ 是整个窗口内同一驻定字母律，$q_j$ 为向粗的实际链，$d_{\rho,a}(j)\le d e^{\lambda|j|}$，$L=\log(e/d)$。窗口及指数选择与该页相同，可为所需的有限组目标重选。

## 次数的含义

以下用 $\mathcal O_k$ 记一批 $p$ 上或其联合表上的量，$k$ 为非负整数或 $\infty$。定义及其泛函、标量版本为
$$
 \begin{aligned}
    X=\mathcal O_k
       &\quad\Longrightarrow\quad
     |X|_{s,m}\le C d^{\min(k,\rho/s)-\epsilon},\\
    D=\mathcal O_k^*
       &\quad\Longrightarrow\quad
     |D(X)|\le C d^{\min(k,\rho(1-1/u))-\epsilon}|X|_{u,M},\\
    a_0=\mathcal O_k^0
       &\quad\Longrightarrow\quad
     |a_0|\le C d^{\min(k,\rho)-\epsilon}.
 \end{aligned}                                                       \tag{1}
$$
此处箭头右侧即各记号的定义，$1<s,u<\infty$，$m\ge0$，$M$ 可足够大，$\epsilon>0$ 任意。均只需对预先指定的有限组同时成立。固定有限维向量用末行。局部柱估计中可另列半宽的多项式，省去层权时标明只用 $L^s$。固定 $k\ge\rho$ 时与下标 $\infty$ 相同。全程可先留其后所需的固定倍 $L$ 步，最后统一取 $\lambda C_*$ 小于每个要求的指数余量。允许把 $\epsilon$ 取得更小，支付任意固定 $L$ 次幂。

在[多线性算子 (2)](tempered.md#多线性乘积的预算)、有限个普通乘积和条件平均中，输入的次数可以相加。若输入次数 $k_i$ 有限且正，总和为 $K$，令各 $1/s_i$ 从下方接近 $k_i/(K s)$，则
$$
           \sum_i\min(k_i,\rho/s_i)
                       \longrightarrow\min(K,\rho/s).
$$
零次槽只须留充分小的正份额，无穷次可改为任一大于 $\rho$ 的整数。泛函版本把 $D$ 本身也计一个槽，预算为 $1-1/u$，分给 $D$ 的份额是 $1-1/v$，其余算子接受测试 $X$ 及各插入并在 $v$ 阶输出。份额总和严格小于预算，故亦可加次。例如
$$
       D=\mathcal O_h^*,\quad H_i=\mathcal O_{k_i}
       \quad\Longrightarrow\quad
         D\,\mathscr L_l(H_1,\ldots,H_l)=\mathcal O^*_{h+\sum k_i}.
$$
$J$ 用任意近于一的矩及[弱矩局部估计 (2)](weak.md#零投影的局部输入)，将 $\mathcal O_k$ 送至 $\mathcal O_k^0$。乘共同有界高矩的固定系数可将标量降为对应的量或泛函。用[两个谱尾 (1)](tempered.md#两个方向的谱尾)按指数权求和时，只在输入与输出间略调一次矩，不按迭代次数调整。凡使用这些规则的有限证明，所需严格余量均可从末端开始倒推。

## 换律时只去掉固定比例以外

固定时刻，在 $B_n$ 或由同一有限细盒经共同核作出的局部联合历史 $\Lambda$ 上写
$$
       g_\Lambda=\frac{q_\Lambda-p_\Lambda}{q_\Lambda+p_\Lambda},
       \qquad G_\Lambda=\{|g_\Lambda|\le1/3\},\qquad
       L_\Lambda=\log(q_\Lambda/p_\Lambda).
$$
此处 $q=q_j$，$n$ 计所用细盒半宽。由给定混合律时的标签预测、Jensen 及单字母正底，
$$
 \begin{aligned}
      (p+q)(G_\Lambda^c)&\le C(1+n)^{a\rho}d^{\rho-\epsilon},\\
      |L_\Lambda|&\le C(1+n)^3,\qquad
      \|L_\Lambda\|_{s,p+q}
           \le C (1+n)^C d^{\min(1,\rho/s)-\epsilon}.
 \end{aligned}                                                       \tag{2}
$$
最后一式在好集用 $|L_\Lambda|\le C|g_\Lambda|$，在坏集用模界。任意子资料同样成立。在两律有共同支撑的有限表读即可，私有记录用相同核产生，无须给每条私有历史设正底。

因此，按[逐层好集换律](../equator/overlap.md#将一份实际变量读在另一份律上)的 $\sharp$，对两端在自身各预定高矩有共同指数层尾的量，用共同盒交换有限次平移、分层、线性组合及联合表读取时，误差可取 $\mathcal O_\infty$。具体先截到 $C L^2$，各低层都有自己的好集保护，合并前后的各项在目标律都有共同高矩，至多多付 $L$ 的固定次幂。它们在所有相关好集的交上准确相等或只剩可在大盒好集上转移的本律截尾。其余处用 (2) 及足够高的固定矩 Hölder，给 $d^{\rho/s-\epsilon}$。截尾以上仍用自己的好集及本律指数尾，层权只多多项式。所用盒、项数及位移为固定对数幂时同理。**在这个换律步骤中不能先付 $d$ 的固定负幂。** 后面允许大原函数时，先在 $p$ 内完成换律，之后只用本律的精确重排。

## 对偶的读取

照[单律上的读取 (2)](../taylor/update.md#对任意测试作真实读取)定义
$$
 \widehat q_j(X)=pX+\sum_{\ell\ge0}p\!\left[
       \mathbf 1_{G_{B_\ell}}
        \left(\frac{q_{j,B_\ell}}{p_{B_\ell}}-1\right)
                    (\Pi^p_\ell-\Pi^p_{\ell-1})X\right].
$$
则 $\widehat q_j(1)=1$，$|\widehat q_j(X)|\le2|X|_{u,0}$，且
$$
   \widehat q_j-p=\mathcal O_1^*,\qquad
      |(\widehat q_j-q_j)f|
             \le C(1+n)^C d^{\rho-\epsilon}\|f\|_\infty             \tag{3}
$$
对任意 $B_n$ 柱成立。第一估计逐层以 $u'$ 阶读好集上的似然差，第二估计直接删掉各层的坏集，有限和不带好集时准确还原。对 $q_j$ 上有模一局部柱逼近，且超过半宽 $C(1+n)$ 后本律误差指数小的 $Z$，同样有
$$
              |\widehat q_j(Z^\sharp)-q_j Z|
                            \le C(1+n)^C d^{\rho-\epsilon}.         \tag{4}
$$
先截到 $C'(1+n+L^2)$，低层每个相邻差带自己的好集，逐项用 (3) 及 $q_j$ 的坏集质量，截尾直接用本律误差。特别取给全部粗表的真实预测时可用完整报告带得到这样的柱逼近。这里没有把 $q_j$ 变成作用于全部 $p$ 等价类的概率。
