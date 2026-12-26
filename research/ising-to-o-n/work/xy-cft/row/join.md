# 给定普通桥后横向开边的增量

**研究推导，待复核。** [删时](loss.md)控制普通桥所消去的磁矩。下面控制另一件事，即在余图上把实颜色桥本身及其补开边放回去，能使两枚任意标记的同簇权增加多少。这与给定两枚远端同簇后再抽取一条实际连接相容。

## 有限图

有限零场铁磁 XY，取 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i$，其余记号用[删时损失](loss.md)。以 $r_i=|X_i|$ 构造 [FK 簇](../arm/cluster.md#把横向开路放进-fk-图)，记
$$
       L_{ij}=r_i r_j\mathbf1_{\{i\leftrightarrow j\}},
                 \qquad \mathbb E L_{ij}=G(i,j)/2 .
$$
端点 $a,b$ 不必互异。以 $2L_{ab}$ 改权，质量为 $G(a,b)$，按[补开](../arm/attach.md#路径给定后的补开)取得一条 $X$ 路及其时间。它们的边缘就是未归一普通桥 $\mu_{ab}$。这是零场下旋转不变的实颜色展开，每条标号路的步权与复桥一样，总量从单分量乘二。记这份记录为 $\omega$，$q=1-T$，给定 $\omega$ 后的期望为 $\mathbb E_\omega$。保留两图的开边，余图的绝对值 $r'_i=\sqrt{q_i}|\cos\theta'_i|$ 满足
$$
              r_i^2=1-q_i+(r'_i)^2 .
$$
原图含全部余图开边，且所走顶点集 $S$ 全在同一簇 $A$。注意这个条件分布中的原图已经按两端改权，余图才是给定振幅 $\sqrt q$ 的普通真空 FK 图。

置
$$
             J_\omega(i,j)=\mathbb E_\omega L_{ij}
                                           -\tfrac12G_q(i,j).
$$
有逐项 $J_\omega(i,j)\ge0$，且
$$
 \boxed{\quad
   \int J_\omega(i,j)\,d\mu_{ab}
     +2\,\mathbb E\left[r_ar_br_ir_j
       \mathbf1_{\{a\not\leftrightarrow b\}}
       \left(\mathbf1_{\{a\leftrightarrow i,\,b\leftrightarrow j\}}
            +\mathbf1_{\{a\leftrightarrow j,\,b\leftrightarrow i\}}
       \right)\right]
              =\tfrac12 C(a+b-i-j).
 \quad}                                                            \tag{1}
$$
右项及方框内不带下标的期望在初图真空中计算。对任意标号重合仍有此式。

逐项非负直接由条件补开。按各簇独立公平号，$2\mathbb E X_a X_b X_i X_j$ 恰为 $2\mathbb E L_{ab} L_{ij}$ 加上方框内第二项。由[迫使两枚同色标记配对](../arm/vacuum.md#记号与抽路)，
$$
           \int \tfrac12 G_q(i,j)\,d\mu_{ab}
                                  =2\mathbb E X_a X_b Y_i Y_j .
$$
全局旋转平均给 $2\mathbb E X_a X_b (X_i X_j-Y_i Y_j)=C(a+b-i-j)/2$，得到 (1)。

特别地，给定记录后以 $f,g\ge0$ 测量，$J_\omega(f,g)$ 至少为并入 $A$ 的**不同**余图簇之间的质量积之和的期望。这里一簇 $D$ 的质量用 $\sum_{i\in D}f_i r'_i$ 或 $\sum_{i\in D}g_i r'_i$，和取有序对。在 (1) 内不能先用 $\omega$ 改变 $f,g$ 再对右边作同样替换。

## 在命中下同时看多列窗

取[远桥命中 (1)](entry.md#远桥的一个命中事件)的全部条件和记号，特别是普通超一次历史及荷比平均降速。本页不使用全部到达步的同时比较，可取更长区间。固定充分小的 $\sigma>0$，任取趋于无穷的 $k\le \sigma N$，置 $s_+=2^kr$，$D=Q_{2s_+}(o)$。在命中 $\mathcal H$ 的归一普通桥下，有
$$
   \boxed{\quad
    \frac1{r^6 a_r}\sum_{i,j\in D}
           [J_\omega(i,j)+(G-G_q)(i,j)]\le 2^{-\sigma N}
       \qquad\text{除去概率 }O(2^{-\sigma N}) .
   \quad}                                                          \tag{2}
$$
确实，由 (1)、[删时 (1)](loss.md#保留同号两枚远腿)和[一端裂腿](../pole/history.md#结论)，左边的条件期望至多
$$
       \frac{C\,2^{6k} a_R^2}{\mu_{ab}(\mathcal H)a_r}\,
            \frac{d_R}{d_{2s_+}}
           \lesssim 2^{6k}\frac{d_R}{d_{2s_+}} .
$$
按荷比条件 $d_R/d_r\lesssim 2^{-\gamma_0 N/2}$，又 $d_r/d_{2s_+}\lesssim 2^{k+1}$，故取 $10\sigma<\gamma_0/2$ 即得。全过程可在充分大有限自由盒使用，右侧的同号矩用 Ginibre 放大到全格，左侧的 $G$ 也可在穷竭后换成全格值。

在 (2) 的记录上，任取概率窗 $f_1,\ldots,f_n$，各点权至多 $C_0 r^{-3}$，支撑在 $D$ 内，$|l-m|\ge2$ 时两支撑相距至少 $c_0r |l-m|$。这些选择容许依赖 $\omega$。记 $F_{A,l}=\sum_{i\in A}f_l(i)r_i$，则
$$
   \boxed{\quad
     \mathbb E_\omega\left(\frac1n\sum_{l=1}^n F_{A,l}\right)^2
                    \lesssim a_r\,\frac{1+\log n}n .
   \quad}                                                          \tag{3}
$$
事实上令 $\bar f$ 为各窗平均，则左边至多为
$J_\omega(\bar f,\bar f)+G_q(\bar f,\bar f)/2$。
第一项由 (2) 只有 $O(a_r2^{-\sigma N})$，且 $n=O(2^k)$。第二项用 $G_q\le G$。按[超一次历史下的两向界](after.md#一次停步)，每对窗至多付 $C a_r/(1+|l-m|)$。近邻窗及重合窗只须用单点权界和 $X_r$ 的定义，分开更远时用二点上界。双和给 (3)。

对命中记录可总取 $n\asymp 2^k$。从盒 $Q_r(o)$ 中的一个走到点出发，读至第一次出 $Q_{\lfloor s_+/2\rfloor}(o)$，按出盒所在面的有向坐标，每增加 $8r$ 取第一次到达点 $v_l$。取 $f_l$ 为 $Q_r(v_l)$ 上的均匀概率，各中心离终点仍远，故在每窗内从中心开始的支撑 $S$ 至少贯穿某一坐标方向的 $r$ 层，方向可逐窗选。由 (3) 及 Cauchy，除去占比 $O(n^{-1/8})$ 的窗，同时有
$$
 \begin{split}
        \mathbb E_\omega F_{A,l}&\le n^{-1/4}\sqrt{a_r},\\
                 f_l(S)&\lesssim n^{-1/4}\sqrt{a_r},\\
  \mathbb P_\omega(F_{A,l}\ge t\sqrt{a_r})&\le t^{-1} n^{-1/4}
                                                   \qquad(t>0).
 \end{split}                                                       \tag{4}
$$
第二行用 $i\in S$ 时 $\mathbb E_\omega r_i\gtrsim1$。若 $q_i<1/4$ 用绝对值关系，否则用余图单角条件密度相对 Haar 的固定下界，因度数和边强有界。

(3) 利用了同一条实际路经过多窗。对单独一个窗，$J_\omega$ 小本身容许 $A$ 并入一个大的余图簇，无从只用不同余图簇之间的增量排除。
