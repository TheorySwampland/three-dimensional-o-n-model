# 按次启用互离壳的条件积与失效概率

**原格研究推导，待复核。** 取[独立自由壳](shell.md#独立自由壳及连接因子)。这里的壳可以内外嵌套，也可在不同位置上。所需的只是各自的加厚区互不交以及多处删边的固定比例余量。在[长回退](retreat.md)上可以选用这样的几何。给出固定参考的全部预定正阶上盖，以及不同真实历史下、每一步只在**已经启用的参考**中读出的条件概率乘积。下文不将这些概率当作原始真实后验的上盖。

## 一只壳与多个替换

先在有限自由大盒的原格上作，$P$ 为真实律。每道壳取两面真角壁及中间共同报告。指定独立自由参考上三者的联合质量 $\pi_i$，同一份报告下两壁改为条件积的质量 $\pi_i^\circ$，均以壁 Haar 测度与报告计数测度作底。令 $H_i$ 为壳宽，使用
$$
           \|\pi_i-\pi_i^\circ\|_1\le C e^{-c H_i} .
$$
两者几乎处处互相支配。事实上有限原格的两壁联合密度严格为正，只要保留的报告在某个正测度的内部配置集合上可达；对于给定的两壁，内部角仍与积 Haar 等价，且报告使用本地私有数。所用报告不跨壁。若在壁上保留格层，取该层与所有格胞的真实输入有严格正距的切面。此处不要求两份壁密度之比有共同上界。

固定 $p_0>1$，选 $0<\alpha<c/(2p_0)$。令
$$
       \varepsilon_i=e^{-\alpha H_i},\qquad
       w_i=\varepsilon_i+(1-\varepsilon_i)
                                  \frac{d\pi_i^\circ}{d\pi_i} .
$$
对任意指标子集 $J$，置
$$
         W_J=\prod_{i\in J}w_i,\quad
         Z_J(\mathcal A)=E_P[W_J\mid\mathcal A],\quad
         z_J=E_P W_J,\quad d\Pi_J=W_J\,dP/z_J .
$$
这些权重正且有限，空集取一。对任意记录域 $\mathcal A$、$0<p\le p_0$，
$$
 \boxed{\quad
     E_P Z_J(\mathcal A)^{-p},\ z_J,\ z_J^{-1},        E_P\left(\frac{dP_{\mathcal A}}{d(\Pi_J)_{\mathcal A}}\right)^p
                      \ \le\ \exp\left(C_{p_0}\sum_{i\in J}
                                                      e^{-c'H_i}\right).
               \quad}                                             \tag{1}
$$
这里及以后逗号隔开的量分别取上界。

先按[多处同时删边](shell.md#独立自由壳及连接因子)，对每一组非负本地函数有
$$
                      E_P\prod_{i\in I} f_i
                     \le C^{|I|}\prod_{i\in I} E_{\pi_i} f_i.
$$
用的是指定子集 $I$ 自己的切口。自由参考下 $E_{\pi_i}|w_i-1|\le C e^{-cH_i}$。又有
$$
          (w_i^{-p_0}-1)_+
                       \le C_{p_0}\varepsilon_i^{-p_0}(1-w_i)_+ ,
$$
由 $[\varepsilon_i,1]$ 上的凸函数割线，$H_i$ 充分大。右侧在 $\pi_i$ 下平均至多 $C_{p_0}e^{-cH_i/2}$。分别展开 $\prod(1+|w_i-1|)$ 和 $\prod(1+(w_i^{-p_0}-1)_+)$，逐子集使用上述删边，就给 $E_P W_J$、$E_P W_J^{-p_0}$ 两个上盖。用条件 Jensen 及 $dP_{\mathcal A}/d(\Pi_J)_{\mathcal A}=z_J/Z_J(\mathcal A)$ 得 (1)。

在 $\Pi_J$ 下可以增加辅助选择位。给定全部壁及报告，每道壳独立选择保留原核的概率为 $\varepsilon_i/w_i$，其余选择使用条件积。未归一密度中前一个选择的因子正是 $\varepsilon_i$，后一个选择的因子是 $(1-\varepsilon_i)d\pi_i^\circ/d\pi_i$。这只是在已经改变的概率下作辅助抽样，不要求它属于真实或带号表给出的报告。

## 每次的历史可以不同

指定互不交的批 $I_1,\ldots,I_m$，$J_j=\bigcup_{l\le j} I_l$，$J_0=\varnothing$。批内可含多道壳。令
$$
              \mathcal F_0\subseteq\mathcal F_1\subseteq
                \cdots\subseteq\mathcal F_m
$$
为真实样本上的递增记录域，允许两次之间任意加读，不要求这些记录都在某一个壳的同一侧。记 $Z_j=Z_{J_j}$，$\varepsilon(I)=\prod_{i\in I}\varepsilon_i$。在第 $j$ 次使用 $\Pi_{J_j}$，以 $\lambda_j$ 表给定 $\mathcal F_j$ 时，本批 $I_j$ 的选择位**全部保留原核**的条件概率。由直接积分
$$
      \lambda_j=\varepsilon(I_j)\,
                          \frac{Z_{j-1}(\mathcal F_j)}{Z_j(\mathcal F_j)} .
                                                                    \tag{2}
$$
这里保留了以前各批的完整权，未给定以前各批的选择位。令
$$
        M_j=\prod_{l=1}^j
                         \frac{Z_{l-1}(\mathcal F_l)}
                              {Z_{l-1}(\mathcal F_{l-1})}.
$$
$M_0=1$，$M_j$ 是在 $P$ 下的正鞅，因为每个新因子给定前一域平均为一。于是
$$
           \prod_{j=1}^m\lambda_j=\varepsilon(J_m)
                              \frac{M_m}{Z_m(\mathcal F_m)} .
$$
任取 $0<\beta<1$，先使 $p_0\ge\beta/(1-\beta)$，再取 $\alpha$。对真实律使用 Hölder 及 (1) 得
$$
    \boxed{\quad
          E_P\prod_{j=1}^m \lambda_j^\beta
                \le\exp\left[-\alpha\beta\sum_{i\in J_m} H_i
                              +C_{p_0}\sum_{i\in J_m}e^{-c'H_i}\right].
            \quad}                                                \tag{3}
$$
因为 $\lambda_j\le1$，同一右侧也上盖未取幂的乘积。每个批甚至可以只有一只壳。若一批中只想逐壳取条件概率，可重复使用同一记录域，按所取的顺序**每次加进一只壳**。乘积仍是 (2) 的整批量。

按路径选择时，要么预先固定每条路径各自的批和记录域，撤去选择条件后再估计，要么要求新增批在前一域可测，并且对末端选出的整批另有 (1) 的上盖。特别地，没有对看完当前全部读数才决定的壳自动沿用 (1)。即使几何全都预先固定，也不能将 (3) 中的 $\Pi_{J_j}$ 直接换成原始真实律或同一个末端参考。

## 一只壳的作用及多壳限制

若第 $j$ 批只有一只，条件记录已含该壳报告并且其它全部资料可按两侧分配，以前的壳及其权也各在一侧，则 $\Pi_{J_j}$ 给定 $\mathcal F_j$ 后的两侧分布，是一份条件积与另一份概率的混合，后者权重为 $\lambda_j$。给定已知报告时，选择新核之后的两壁因子相乘，所有连接因子和以前的改权均不跨壁。故这两侧的联合条件律相对条件边缘积的变差至多 $6\lambda_j$。由 (3) 可以在不同历史下相乘这种**分别在当步参考中**计算的条件相关。

一次启用多只壳时，不能只用一份样本的 (2)。若两份样本在每道壳至少一份取了原核，但两份取原核的地点不同，交换不一定相消。下一节处理这一差别。

## 先放入非负上盖

固定全体所用壳 $J_m$。改用递减的非负权
$$
         b_i=\max(1,w_i),\qquad
         V_j=\prod_{i\in J_j} w_i\!
                  \prod_{i\in J_m\setminus J_j} b_i,\qquad
                   L_j(\mathcal A)=E_P[V_j\mid\mathcal A].
$$
记 $dQ_j=V_j\,dP/E_P V_j$。这是辅助正参考，不是带号候选。以前未动的壳也先给 $b_i$，故 $V_m\le V_j\le V_0$，并且
$$
       E_P V_0,\qquad E_P V_m^{-p_0}
                 \ \le\ \exp\left(C_{p_0}
                              \sum_{i\in J_m}e^{-c'H_i}\right) .    \tag{4}
$$
第一项因为 $b_i\le1+|w_i-1|$，和 (1) 同一证明。

第 $j$ 批的壳从内向外分开两端，$\mathcal F_j$ 给出这些壳的完整报告。各段另给的资料须能按段分配。其它批的所有权重在本次的分段中各自留在单独一段。令
$$
        v_j=\big\|Q_j(X_j,Z_j'\mid\mathcal F_j)
                  -Q_j(X_j\mid\mathcal F_j)Q_j(Z_j'\mid\mathcal F_j)
            \big\|_1 .
$$
两端 $X_j,Z_j'$ 的位置按本批使用，允许在真壁上。则
$$
        v_j\le C\,2^{|I_j|}\varepsilon(I_j)
               \left(\frac{L_{j-1}(\mathcal F_j)}
                          {L_j(\mathcal F_j)}\right)^2 .             \tag{5}
$$

证明在两份独立 $Q_j$ 共有同一 $\mathcal F_j$ 时展开本批的选择位。若有一道壳在两份中都用条件积，按[第一道双条件积的交换](shell.md#两份交错的乘法估计)，对内外相关的有号贡献相消。交换只涉及本次的壳及其它段内两份共同的权，哪一份在此前用过何种批次并不进入交换。剩下事件中，每一只壳都至少有一份取了原核。指定这一份，至多 $2^{|I_j|}$ 种选择。用未归一质量，指定的一份在该壳仅有因子 $\varepsilon_i\le\varepsilon_i b_i$，另一份是 $w_i\le b_i$。因此两份未归一质量至多按两份 $V_{j-1}$ 乘 $\varepsilon(I_j)$。除以两份的归一量即得 (5)。不需要为拆分取同一份失败样本。

定义
$$
     r_j=\frac{L_j(\mathcal F_j)}{L_{j-1}(\mathcal F_j)}\le1,
          \qquad
     M_j^*=L_0(\mathcal F_0)
          \prod_{l=1}^j\frac{L_{l-1}(\mathcal F_l)}
                             {L_{l-1}(\mathcal F_{l-1})}.
$$
仍为正鞅，$E_P M_m^*=E_P V_0$，且 $\prod_{j=1}^m r_j^{-1}=M_m^*/L_m(\mathcal F_m)$。所以 $2\beta<1$，$2\beta/(1-2\beta)\le p_0$ 时，
$$
    E_P\prod_{j\in D} v_j^\beta
       \le C^{\sum_{j\in D}|I_j|}
       \exp\left(
         -\alpha\beta\sum_{j\in D}\sum_{i\in I_j} H_i
            + C_{p_0}\sum_{i\in J_m}e^{-c'H_i}\right)              \tag{6}
$$
对任意 $D\subseteq\{1,\ldots,m\}$ 成立。确实对选中批次的 $r_j^{-1}\ge1$ 乘积可再补足其余批次，再对 $M_m^*$ 用 Hölder 及 (4) 即可。

## 用同一个参考承接各次切换

上述递减权还能给已揭露记录一份相容参考。置
$$
         \frac{d\Pi_*}{dP}=\frac{V_m}{E_P V_0}
                                 \prod_{j=1}^m r_j^{-1} .          \tag{7}
$$
这是正概率。实际上 $V_j/r_j$ 和 $V_{j-1}$ 在 $\mathcal F_j$ 上边缘相同，而前面各次的 $r_l$ 在 $\mathcal F_j$ 可测。由后向前逐项替换即得总质量一。并有
$$
   E_P\left[\frac{d\Pi_*}{dP}\ \middle|\ \mathcal A\right]
       =\frac{L_j(\mathcal A)}{E_P V_0}
                                  \prod_{l\le j} r_l^{-1},
       \qquad \mathcal F_j\subseteq\mathcal A\subseteq
                                           \mathcal F_{j+1},
                                                                    \tag{8}
$$
约定 $\mathcal F_{m+1}$ 为全表。故给定 $\mathcal F_j$ 后，直到 $\mathcal F_{j+1}$ 为止的联合输入条件核都等于 $Q_j$ 上相应的条件核。若 (5) 中所用的两端记录在 $\mathcal F_{j+1}$ 里，这一项也可直接用 $\Pi_*$ 计算。

尤其重要的是
$$
             \frac{dP}{d\Pi_*}\le\frac{E_P V_0}{V_m}.
$$
由 (4) 及条件 Jensen，对任意记录域 $\mathcal A$ 都有
$$
      E_P\left(\frac{dP_{\mathcal A}}{d(\Pi_*)_{\mathcal A}}\right)^{p_0}
                   \le \exp\left(C_{p_0}
                               \sum_{i\in J_m}e^{-c'H_i}\right).    \tag{9}
$$
因此这份切换保持此前边缘，也保留了[外端分数](../sixshell/response.md#外端与分数)所用的任意预定正阶上盖。

(8) 用在[隐藏乘子的追加先决](hidden.md#追加先决)时有具体范围。若所需的末表在下次切换以前读完，且本次的 $V_j$ 不读取被消去的本地私有数，则同一私有核仍可使用。若在其中还有其它切换，补偿因子 $r_l$ 可能已读这枚报告，不能自动声称同核。又如本次的带只在预定某一分支中才知道位置，(7) 的起始上盖 $V_0$ 可能随该分支不同，需要另外保证前缀展开所读的参考一致。本页没有将 (6) 直接应用到原始真实后验，也未消除[外端转移 (4)](../sixshell/response.md#整个前缀的恒等式)的最后误差。
