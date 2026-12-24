# 各剂量下的单点预测高矩和局部后验二点

**研究推导，待复核。** 三维最近邻零场球面铁磁图，任意固定有限 $N\ge3$，取周期磁化率端点 $\beta_*$ 的全格态。仍用[全剂量上界](high.md)的原格点自旋 $S_i=\sqrt2\,s_i$。本页不要求 W、二荷纪录或 $R g_R$ 的正下界。

## 结论

给任意有限集合上的高斯线性报告，总精度矩阵逐历史至多 $t I$，可用[自适应线性试验](../posterior/prediction.md#有限总精度)。帽号记给定报告后的预测。对 $0<t\le1$、任意格点 $i$，边长 $L\asymp t^{-1/2}$ 的任意立方体 $B$，有
$$
     \boxed{\qquad
         \|\widehat S_i\|_{L^p}\le C_p\,t^{1/4},\qquad
         \big\|\ \|\widehat{S_B S_B^{\mathsf T}}\|_{\rm op}
                                      \ \big\|_{L^p}\le C_p L^2
                   \quad(1\le p<3).
           \qquad}                                                   \tag{1}
$$
这里 $S_B$ 合并盒内全部实轴为一列。第二式控制给定报告后**事后选择的单位方向**的二阶矩，允许报告远比 $B$ 大。用最大特征值的凸性，给定一份更强的报告证明即够，故下文先在大盒上给足 $t$ 的全轴报告。最后用平移收回，若读全空间可用鞅收敛。

## 从两种精度得到单点高矩

在边长为大整数的立方体 $D$ 上报告全部 $S$，记为 $Y=\sqrt t S+Z$。另取小块宽 $l\le c t^{-1/2}$ 的块平均补投影 $Q_l$。可任意扩大 $D$ 使完整铺块。再读独立噪声的一份 $\sqrt u Q_l S$ 报告，$u l^2\le c_*$。联合报告对纯噪声的相对熵至多
$$
                           C |D|(t^{3/2}+u^2l).                    \tag{2}
$$
确实先只读 $Y$ 中删去宽 $\lfloor c_1 t^{-1/2}\rfloor$ 的块均值后的部分，以 $Q_*$ 表相应高通投影。两份高通报告的密度平方积分等于
$$
       \mathbb E\exp\big(t S^{\mathsf T}Q_* S'
                               +u S^{\mathsf T}Q_l S'\big)
$$
其中 $S'$ 独立同分布。按两项 Cauchy，用[两次高斯支配 (3)](high.md#删去块均值的报告)控制对数。余下 $Y$ 的块平均在给定其他报告后的相对熵至多 $t\mathbb E\|(I-Q_*)S\|^2/2\le C |D| t^{3/2}$，由条件凸性。这一步取 $t$ 充分小，两种块宽都可用相应尺度的固定倍率长方块，余下 $t$ 用有界性。

令 $m=\mathbb E[S\mid Y]$。给定 $Y$ 后第二份报告的均值为 $\sqrt u Q_l m$，相对标准高斯的熵至少为均值平方的一半。取 $u=c_2 t^{3/4}l^{-1/2}$，(2) 给
$$
                  |D|^{-1}\mathbb E\|Q_l m\|^2
                                      \lesssim t^{3/4}\sqrt l .
                                                                    \tag{3}
$$
低频部分每点的 $q$ 阶范数至多 $C_q l^{-1/2}$，用条件 Jensen 和[全格高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)，任意固定 $q\ge2$ 均成立。

取 $1\ll a\lesssim t^{-1/4}$，$0<\theta<1$，令 $l$ 与 $t^{-1/2}a^{-2+\theta}$ 同阶。得到
$$
     \frac1{|D|}\sum_{i\in D}
                \Pr\{|m_i|>a t^{1/4}\}
                     \le C a^{-3+\theta/2}+C_q a^{-q\theta/2}.
$$
第一项由 (3) 的二阶尾，第二项用低频高矩。先选足够小的 $\theta$ 再取 $q$ 足够大，对阈值积分即得 (1) 首式的位置平均。对每个 $a$ 可在同一大盒改用边长介于 $l$ 与 $2l$ 的铺块，因而不必根据 $a$ 改变大盒。按[全剂量证明](high.md#加回低频)把原来的整份有限报告和目标点一起平移到 $D$ 内，条件 Jensen 再求平均即得逐点结论。

## 按第一份报告选取许多小盒

将 $D$ 铺成 $m_0$ 个边长 $L$ 的盒。对每个盒 $B$ 记 $M_B=\mathbb E[S_B S_B^{\mathsf T}\mid Y]$。以下先作位置平均，证明
$$
         \frac1{m_0}\sum_B
                 \Pr\{\|M_B\|_{\rm op}>a L^2\}\le C a^{-3}
                              \qquad(a\ge1).                         \tag{4}
$$
只需 $1\ll a\le C L$，因为 $\|S_B\|^2=2 L^3$。在每盒再按 $l\asymp A L/a$ 铺小块，$A$ 取足够大的常数，只需 $a\ge 2A$，用 $P_l,Q_l$ 表小块均值和其正交补。由红外支配，
$$
      \mathbb E\exp\left(c\,\|P_l S_B\|^2/L^2\right)
                                  \le \exp(C L/l).
$$
事实上大盒格林矩阵的算子范数至多 $C L^2$，小块平均后迹至多 $C L^3/l$，将标准高斯源积分得到。由 Jensen，$\operatorname{tr}(P_l M_B P_l)>a L^2/4$ 的概率至多 $e^{-c'a}$，先选 $A$ 足够大。由于 $M_B$ 半正定，只须处理 $\|Q_l M_B Q_l\|_{\rm op}>a L^2/4$ 的盒。

看完 $Y$ 后把所有这样的盒子记为集合 $\mathcal H$，在其中加读独立的 $\sqrt u\, Q_l S_B$ 高斯报告 $V_B$，$u=c_2 l^{-2}$。对 $B\notin\mathcal H$ 只给纯噪声。取参考为 $Y,V$ 全部纯噪声再乘一个独立的盒集概率 $\pi$，在这个参考下只在定义测试时按实际的 $\mathcal H$ 读集合。真实联合律指 $(Y,V,\mathcal H)$。给定 $Y$ 后的相对熵至少为
$$
             c u\, a L^2\,|\mathcal H|-C|\mathcal H|.
$$
取每个入选盒的最大特征向量 $v_B$，变分测试用 $\tfrac14\sum_{B\in\mathcal H}\langle V_B,v_B\rangle^2$ 即可，给定第一份报告后参考下各个投影独立标准。也可直接在给定 $Y,\mathcal H$ 的条件相对熵中使用。

## 选集的熵代价

设 $D_{\rm all}$ 为上述联合相对熵。则
$$
         D_{\rm all}\le
           C m_0 + C u^2 L^3 l\,\mathbb E|\mathcal H|
                                      +3\mathbb E[-\log\pi(\mathcal H)].
                                                                    \tag{5}
$$
为证，仍把 $Y$ 分解成高通 $Y_H=Q_*Y$ 与低频 $Y_L$。先看 $(Y_H,V,\mathcal H)$ 的联合律。对给定集合 $J$，把事件 $\mathcal H=J$ 所给的未归一子概率关于 $Y_H,V$ 的纯噪声密度记为 $q_J$。它逐项至多为事先固定 $J$ 时那两份高通报告的密度，因只须去掉入选事件。由 (2) 的高通部分，且只在 $J$ 的小块上作第二份支配，
$$
                \int q_J^2\,d\gamma\le
                         \exp(C m_0+C u^2 L^3 l |J|).
$$
在真实律下，对 $\log\big(q_{\mathcal H}\pi(\mathcal H)
\exp(-C u^2L^3 l|\mathcal H|)\big)$ 用 Jensen，其期望至多 $C m_0$。换成相对熵用的 $q_{\mathcal H}/\pi(\mathcal H)$，再付 $2\mathbb E[-\log\pi(\mathcal H)]$。

最后补回 $Y_L$。给出真实自旋、$Y_H$ 和选集后，第二份报告对 $Y_L$ 不再增加信息。故其条件熵费用至多
$$
  \mathbb E D\big(\mathcal L(Y_L\mid S,Y_H,\mathcal H)\Vert\gamma_L\big)
         =\tfrac12 t\mathbb E\|(I-Q_*)S\|^2+
                                 I(Y_L;\mathcal H\mid S,Y_H).
$$
第一项是 $O(m_0)$，第二项至多为选集熵，从而得 (5)。这一步保留了低频报告对选集的影响。

令 $\pi$ 对每个盒独立取入选概率 $e^{-\delta a^3}$，$\delta>0$ 充分小。对充分大的 $a$，
$$
              \mathbb E[-\log\pi(\mathcal H)]\le
                       \delta a^3\mathbb E|\mathcal H|+C m_0 .
$$
前述下界中 $u a L^2\gtrsim c_2 a^3/A^2$，而 $u^2 L^3 l\lesssim c_2^2 a^3/A^3$。按顺序选大 $A$、小 $c_2$、更小 $\delta$，合并上下界后得到 $\mathbb E|\mathcal H|\lesssim m_0 a^{-3}$。这就证明了 (4)。尾积分得到任意 $p<3$ 的位置平均。将所需盒和给定的原报告同时平移到这些铺块，在足够大的 $D$ 上可取至少半数块，再用条件 Jensen 即得 (1) 次式。
