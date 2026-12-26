# 活动方向与真实噪声的条件信息

**研究推导，待复核。** 在[全图降维](../marked/volume.md)或[两端压缩](../marked/relay.md)后，方向表可以依赖所有补充记录。即使真实磁报告的剂量很大，也不能把这张表直接当成事先确定的物理测试。下面给两种允许的依赖。第一种允许表有任意多的变化，只计给定整份真自旋后的信息。第二种允许先看完全部真实报告，再选择有限维空间。后者用非零全格距磁场极限 W，不用柱曲率。

## 只计真实噪声

在格点集 $B$ 上用 $X=(b s_i)_{i\in B}$，$b>0$，$s_i\in\mathbb R^2$ 为真实自旋。给定整份真样本及初始资料 $D$，读
$$
               Y=\sqrt u X+N,\qquad u>0 ,
$$
$N$ 为独立标准高斯向量。这里允许 $D$ 含同一真样本的其它报告，要求 $N$ 独立于真样本和 $D$。在已知 $D,Y$ 后再补任意记录，全部已知量生成 $\mathcal F$，给定它们的律记为 $\pi$。仍把 $s$ 写作整份真样本，可含端内私有量。取任意 $\mathcal F$ 可测的正交投影 $P$，秩至多 $m$。则
$$
 \boxed{\quad
       u E\operatorname{Tr}(P\operatorname{Cov}_\pi X)
          \le E|PN|^2
          \le 4 I(P:Y\mid s,D)+2m\log 2 .
       \quad}                                                      \tag{1}
$$
事实上 $Y$ 已知，故 $u\operatorname{Cov}_\pi X=\operatorname{Cov}_\pi N$。第二式先给定 $s,D$，把 $P,N$ 的联合律和两个条件边缘的乘积比较。乘积下 $E\exp(|PN|^2/4)\le2^{m/2}$，用相对熵变分式并平均。右项的 $N$ 可以换成 $Y$，因为给定 $s$ 后两者互定。

特别，若存在一张可依全部真自旋和 $D$ 的候选表，每次实际用的投影在其中 $M$ 个元素里，右端至多 $4\log M+2m\log2$。候选表本身可以任意复杂，不必由实际观察者算出。只要求**选中的投影**可由实际终局算出。也可以只在估计信息时再给出只依赖真样本及与本次噪声无关的随机数的资料，第一式仍按原来的 $\pi$ 取。

给定终图函数 $L$，$\operatorname{Var}_\pi L\le1$，写
$$
     d=\operatorname{Cov}_\pi(L,X),\qquad
                    d d^\top\preceq\operatorname{Cov}_\pi X .
$$
这个式子由 Cauchy 成立。取单位向量 $w$ 的投影 $P=w w^\top$，(1) 即控制 $E|w\cdot d|^2$。例如在[保均值铁磁图](../marked/line.md)的内部格点写 $s_i=y_i+e_i x_i$，已知处 $x_i=0$。若 $c_i=\operatorname{Cov}_\pi(L,x_i)\ge0$，取非负确定权 $f$，$\sum f_i^2=1$，$w_i=f_i v_i$，$|v_i|=1$，则
$$
        u E\left(b\sum_i f_i c_i\,v_i\cdot e_i\right)^2
                    \le4 I(w:Y\mid s,D)+2\log 2 .                  \tag{2}
$$
取 $v_i=e_i$ 可读出正和。也允许用近似表，只要加权内积保持正和的固定倍数。对分歧 FK 簇 $\mathcal C$ 同样有
$$
       2u b^2 E\sum_{C\in\mathcal C}
            \left(\sum_{i\in C}r_i f_i v_i\cdot e_i\right)^2
                     \le4 I(w:Y\mid s,D)+2\log 2 .                 \tag{3}
$$
这里 $w$ 只须在给定终图时已知。确实[分歧磁窗公式 (4)](../marked/volume.md#真正的分歧簇)的第一式给定终图就成立。

还可以在第二份样本、分歧点和开闭已经给定后选方向，但此时另付信息。具体地，给定 $\mathcal F$ 抽两份 $s,s'$，相应 $N=Y-\sqrt u X$ 与 $N'=Y-\sqrt u X'$。对任意依两份及簇表的秩 $m$ 投影，
$$
 u E|P(X-X')|^2
   \le 2 E(|PN|^2+|PN'|^2)
   \le 8 I(P:Y\mid s,D)+8 I(P:Y\mid s',D)+8m\log2 .
$$
若 $P$ 未读分歧簇的号，左侧可再按独立公平号计算。此处两个真样本各自都和 $D,Y$ 有初始边缘，不需要两份噪声无条件独立。

## 看过全部真实报告的候选空间

给定 $D,Y$ 的协方差记为 $C$，给定所有补充记录的协方差记为 $C_\pi$，都是 $X$ 的协方差。再独立抽另一份补充记录得 $\pi'$。给定 $D,Y$，两次各自从后验重新取真样本再生成记录，不共用真自旋。则
$$
 \begin{aligned}
    E\operatorname{Tr}(C_\pi C_{\pi'})
            &\le E\|C\|_{\rm HS}^2 ,\\
    E|d\cdot d'|^2&\le E\|C\|_{\rm HS}^2 ,\\
    E\operatorname{Tr}(P C_\pi)
            &\le \sqrt m\, E\|C\|_{\rm HS} .
 \end{aligned}                                                      \tag{4}
$$
最后一式的秩 $m$ 投影只看 $D,Y$。由条件全方差，$\bar C=E(C_\pi\mid D,Y)\preceq C$。首式左侧即 $E\operatorname{Tr}\bar C^2$。第二式由正半定序，末式用 $\operatorname{Tr}(P C)\le\sqrt m\|C\|_{\rm HS}$。若在 $D,Y$ 后列出 $M$ 枚单位向量，补充记录后再挑一枚，只需取它们的张成空间，故末式用 $m=M$ 即可。

在三维最近邻自由 XY 的 $\beta_\chi$ 处假设 W，按[贴面试验](../tilt/step.md)固定壳和 $D$。具体取 $b=a^{3/2}z_a$，$a$ 为格距，$z_a$ 为使二点核趋于 $|x-y|^{-q}$ 的单位。$B$ 为固定有界区 $U$ 所含格胞，边界零测，$D$ 可取有界盒上任一固定有限精度的全白报告或其降级。写 $\alpha=q/(3-q)<1$，$u$ 独立均匀于 $[t,2t]$ 并在取条件律前公开。则对 $t$ 大于 $D$ 的精度且 $t\ge1$，
$$
      \boxed{\qquad
        \limsup_{a\downarrow0}E\|C\|_{\rm HS}^2
                          \le C_0 |U|\, t^{\alpha-1}.
             \qquad}                                               \tag{5}
$$
这里期望包含 $u$，常数与初始精度无关。条件信息式 (1) 至 (3) 用 $t$ 代左边的 $u$ 且把 $u$ 并入 $D$ 即可。

证明先令 $m_v$ 为给定 $D$ 再给 $B$ 上剂量 $v$ 的后验均值。有限格的[后验鞅等式](../isolation/volume.md#单位体积的信息)给
$$
       E\|C\|_{\rm HS}^2
           =\frac{E|m_{2t}|^2-E|m_t|^2}{t}
           \le \frac1t E|E[X\mid\text{整盒剂量 }3t]|^2 .
$$
最右用足够大的同一盒，能模拟 $D$ 与新增报告。为保留 $|U|$，直接传递所取子向量的预测范数。

具体地，[原格协方差轨道](../isolation/trajectory.md#后验公式及路径)在每个固定 $v$ 给出扣去匹配高斯线性项后预测均值向量按二阶范数收敛。其假设 (1) 由[全列的严格指数](../endpoint/strict.md)和[二点正规变化](../normalization.md#标度和指数)满足，且二点核按 Hilbert–Schmidt 范数收敛。后者也使线性项 $\sqrt v\,A_a(I+vA_a)^{-1/2}Z_{a,v}$ 在同一耦合下按二阶收敛，其中 $A_a$ 为全盒信号协方差，$Z_{a,v}$ 为白化读数。事实上白化读数有单位协方差，故算子误差按 Hilbert–Schmidt 范数上界。对极限算子再用有限秩逼近，末端最大耦合下读数相同的概率趋一，每个固定方向由 Wick 及高斯噪声有一致四阶矩。限制到 $B$ 的格胞并在极限限制到 $U$ 后仍有二阶收敛。因此[二进方窗的逐点预测 (2)](../concentration/dyadic.md#结论)在极限给 $C_0 |U| t^\alpha$，证明 (5)。

于是若一项正磁化差 $b\sum f_i c_i$ 在概率有正下界的终局上至少为固定常数，且某个单位方向表在该集上保留其固定比例，则 (2) 迫使它给定真自旋后仍有至少 $c t-O(1)$ 的噪声信息。若先看真实报告再列候选，(4) 和 (5) 迫使候选张成空间的秩至少为 $c_U t^{1-\alpha}$。同时独立两份终局的磁化差向量内积在均方中趋零。这些结论允许补充记录在不同格距完全改变。尚未从[贯穿所需的终图](../marked/relay.md)取得正和下界或低信息方向表。
