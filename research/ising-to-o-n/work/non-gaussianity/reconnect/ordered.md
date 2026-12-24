# 有序耦合后再作一次有噪声的聚合

**研究推导，待复核。** [额外读数](../positive/probe.md)的各窗口可取为递增函数，但把窗口和作高斯报告不一定保持格条件。以下只在报告以前取一次有序耦合。对报告后临时选出的稀有事件，可以把原样本的截断放在整个选择之外。参照样本的截断仍有损失。文末给出一组足够的幂次。

## 一次选择

设 $X=(X_1,\ldots,X_M)$ 的律为 $\mu$，取独立的标准高斯 $G\in\mathbb R^M$，置
$$
                V=\sqrt t\,X+G,\qquad S(X)=\sum_{i=1}^M X_i .
$$
给定 $m$ 个概率为 $p_a>0$ 的事件 $E_a$，对每个 $a$ 都有一份耦合
$$
              X^+\sim \mu(\,\cdot\mid E_a),\qquad
              X^0\sim \mu,\qquad X^+\ge X^0 .
$$
事件也可以读入 $X$ 以外的资料，高斯与全部这些量独立。例如 $\mu$ 由给定[报告历史](../cascade/switch.md)后的振幅生成，$X_j$ 是各自确定的递增函数，$E_a$ 是振幅递增事件。令振幅倾斜为该事件的指标，正关联给出随机支配，故有这种耦合。有限划分时可用网络流的割条件，分布在欧氏空间时再由紧性取细网格极限。历史给定以后只用下面的数值不等式，故无需对所有历史共同选取耦合。

给定好集 $\mathcal G$，设每个耦合在 $X^+\in\mathcal G$ 且避开某例外集时都有 $t|X^+-X^0|^2\le D$，例外集在第 $a$ 份耦合下的概率至多 $r_a$。任意只依赖 $V$ 的选择 $J(V)\in\{1,\ldots,m\}$ 和任意 $p>1$ 满足
$$
 \boxed{\quad
 \Pr(E_{J(V)})\le \mu(\mathcal G^c)+\sum_a p_a r_a
   +e^{(p-1)D/2}\left(\sum_a p_a^p\right)^{1/p}.
 \quad}                                                             \tag{1}
$$
同一上界也适用于 $\mathbb E\max_a\Pr(E_a\mid V)$。若 $p_a\le e^{-L}$，最后一项的下确界至多
$$
                      \exp(-L+\sqrt{2D\log m}) .                   \tag{2}
$$
当 $2\log m>D>0$ 时取 $p=\sqrt{2\log m/D}$。若 $2\log m\le D$，取 $p\downarrow1$ 即得更直接的 $m e^{-L}$。$D=0$ 取 $p\to\infty$。

为证 (1)，先一次性去掉 $X\notin\mathcal G$ 的事件。在每个 $a$ 上用条件律展开，去掉例外集所失至多为 $p_a r_a$。固定耦合中的两个向量，将均值 $\sqrt t X^+$ 的高斯密度除以均值 $\sqrt t X^0$ 的高斯密度，比值在后者下的 $p$ 阶范数等于 $\exp((p-1)t|X^+-X^0|^2/2)$。对 $\{J(V)=a\}$ 用 Hölder，再对耦合平均并用凹性，所得项至多为
$$
             p_a e^{(p-1)D/2}\Pr(J(V)=a)^{1-1/p} .
$$
最后的概率已经是参照律下的无条件概率。再对 $a$ 用 Hölder 得 (1)。取后验概率最大的下标即得期望版本。整个计算在已有资料给定时也逐份成立。

## 单侧截断

任取实数 $s_*$，正数 $u_+,u_-,v_+,v_-$。可取
$$
 \begin{aligned}
     \mathcal G&=\{\max_i X_i\le u_+,\ S(X)-s_*\le \sqrt M v_+\},\\
     r_a&=\Pr(\min_i X_i<-u_-\ \text{或}\ S(X)-s_*<-\sqrt M v_-),\\
     D&=t\sqrt M(u_++u_-)(v_++v_-).
 \end{aligned}                                                       \tag{3}
$$
这是因为在两端所留范围内，每个差非负且至多 $u_++u_-$，差的总和至多 $\sqrt M(v_++v_-)$。上下两端可用不同门槛。对递减事件只需将全向量取负。

若在 $V$ 中将各 $X_i$ 换为逐坐标非降、值在 $[-B,B]$ 内且 Lipschitz 常数至多一的变换 $\varphi_i(X_i)$，则 $u_++u_-$ 可直接改为 $2B$，两端的坐标截断都可去掉，两个总和仍用原始的 $S$。例如先对输入截断，若真实输入全部落在截断范围，耦合下的报告与原报告逐样本相同。对任意只读 $V$ 的选择，一次性排除这份原样本的例外即可。

## 窗口表的数值

取 $h\downarrow0$，$M\asymp h^{-2}$，$t\sqrt M\le h^{-\nu}$。考虑至多 $(C M)^K$ 个事件，$K=\lceil h^{-\delta}\rceil$。以下仅是充分条件。假设每个事件的概率不超过 $e^{-K^{1-\zeta}}$，$\zeta>0$ 充分小。对坐标先作截断，$B=h^{-\epsilon}$，并设
$$
 \begin{aligned}
       &\Pr(\max_i|X_i|> B\ \text{或}\ S(X)-s_*>\sqrt M h^{-\epsilon})
                                      \le e_+,\\
       &\Pr(S(X)-s_*<-\sqrt M K^\gamma)\le e^{-K^{1+\epsilon}},
                        \qquad 0<\gamma<1 .
 \end{aligned}
$$
若 $\nu+2\epsilon<\delta(1-\gamma-2\zeta)$ 且 $\epsilon<\delta\gamma$，则对原始报告亦有
$$
            \mathbb E\max_a\Pr(E_a\mid V)
                               \le e_++O_l(h^l)\qquad(l>0).
$$
确实 $\log m=O(K|\log h|)$，截断以后 $D\lesssim h^{-\nu-\epsilon}K^\gamma$，所以 $\sqrt{D\log m}=o(K^{1-\zeta})$，并且 $m e^{-K^{1+\epsilon}}$ 也小于任何固定幂。若有统一的单侧次高斯尾，可以取任一 $1/2<\gamma<1$，再选 $\nu,\epsilon,\zeta$。

在[相隔很远的窗口](../positive/distant.md#间隔开的窗口)中，零场和开关先验给出对每个固定疏表的截断和浓缩。取任意固定很小的 $\delta$ 和充分分离的表，该页 (4) 可给出这里的初值 $e^{-K^{1-\zeta}}$。但同页 (2) 直接用于总和只给指数尾，所需 $\gamma<1$ 并未得到。即便零场有更好的尾界，若先给了实际报告的过去，再用 (1)，还需在这份过去下控制候选事件的初始概率。这里不声称已验证这两个条件。
