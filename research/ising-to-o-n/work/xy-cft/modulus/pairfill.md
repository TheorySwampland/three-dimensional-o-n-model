# 四字质量在两组位置上分别消去

**固定共形聚点上的条件判据，待复核。** 用[漏去四枚字母的后验](omit.md)。在外壁也具有完整分隔的条件下，只须处理四字上和为零的 $C_I$。给出它的一种定量分解就能补出第五字质量 $G$。允许在一步中替换四个指定位置，无须每次只改一行。

## 分解条件

沿用 $X=(X_1,\ldots,X_4),Y,W$、$\mu_j,C_I,Q_I,G$ 及 $m=O(\rho^3)$，其中 $\log N=o(\rho)$，$\rho^3=o(N)$。除[第五字分隔 (5)](omit.md#第五字的远端)外，假定对任意两组位置 $I,J'$，可取两组位置的共同近区，大小仍至多 $C\rho^3$。令 $H=X^{-(I\cup J')}$，即每行略去这两组中所列的一枚或两枚字母，$Y_{\rm f}$ 为第五字的近区外记录。需要
$$
       E\,d_{\rm TV}\big(
             \mathcal L(X,Y_{\rm f}\mid H),\,
             \mathcal L(X\mid H)\otimes\mathcal L(Y_{\rm f}\mid H)
                                \big)\le C N^C e^{-c\rho}.           \tag{1}
$$
字母实际增读时只涉及固定至多八处。和所引页一样，在完整报告中只要为这些位置的若干簇提供互离厚环即可，近区可以扩大固定倍。

取[六字判据 (2)](../weakform/six.md#五份资料上的交错密度)所需的矩阶 $p_*$，固定任一 $t>p_*$。假设存在四字有号质量 $D_{I,J'}$，满足
$$
  \begin{gathered}
      D_{I,J'}=-D_{J',I},\qquad
      \sum_{X_j(i_j)}D_{I,J'}=0
                       \quad(1\le j\le4,\ I=(i_1,\ldots,i_4)),\\
      \sum_{I,J'}\|D_{I,J'}\|_{t,4}\le \exp(o(\rho)),\qquad
      \sum_I \left\|C_I-\sum_{J'} D_{I,J'}\right\|_{p_*,4}
                                       =O_K(N^{-K})\quad(K>0).
  \end{gathered}                                                     \tag{2}
$$
第一行由交错性也对 $J'$ 列的各位成立。则 $J(H_{\rm Casimir})=0$，其中 $H_{\rm Casimir}$ 是[单格及双格的物理势](casimir.md#得到真正的势)，与本页的条件表 $H$ 不同。

## 有号的两个补字核

对每一对 $I,J'$，在 $Y,W$ 上取同一近区，近区记录下标记作 $\rm n$。记
$$
   Q_{I,\rm n}(dY_{\rm n}\mid X^{-I},Y_{\rm f})
              =\mathcal L(Y_{\rm n}\mid X^{-I},Y_{\rm f}) .
$$
$J'$ 与 $W$ 也用该记号。任取一份近区上的固定概率 $\lambda$。令
$$
 \begin{split}
    R_{I,J'}(dY,dW\mid X)
       ={}&\mathcal L(dY_{\rm f},dW_{\rm f}\mid H)\\
       &\times\left[
          Q_{I,\rm n}(dY_{\rm n}\mid X^{-I},Y_{\rm f})
                            \lambda(dW_{\rm n})
          +\lambda(dY_{\rm n})
            Q_{J',\rm n}(dW_{\rm n}\mid X^{-J'},W_{\rm f})
                          -\lambda(dY_{\rm n})\lambda(dW_{\rm n})
                \right].
 \end{split}                                                        \tag{3}
$$
三个乘积分别只用 $X^{-I},X^{-J'},H$。因而
$$
              \pi_j(D_{I,J'}R_{I,J'})=0
                                  \qquad(1\le j\le4).               \tag{4}
$$
这是选择有号核的原因。直接将两个近区条件核相乘时，可能在同一行同时读到两组删位。

每项相对真实条件核 $\mathcal L(Y,W\mid X)$ 的密度绝对值至多为 $\kappa^{-8-2m}$，常数中的 $m$ 按扩大的共同近区计。远端按[删除条件的比较](omit.md#一次六字补全)只删了八位，近端只用单格正底。因此令
$$
                B'=3\mathop{\rm Alt}_6
                        \sum_{I,J'} D_{I,J'}R_{I,J'}
$$
就有 $\log(2+\|B'\|_{t,6})=o(N)$。


## 只在远端支付条件差

忘掉 $W$ 后，(3) 给 $Y$ 的核
$$
           \widetilde Q_I
             =\mathcal L(dY_{\rm f}\mid H)
                           Q_{I,\rm n}(dY_{\rm n}\mid X^{-I},Y_{\rm f}).
$$
允许依赖 $J'$。它与 $Q_I$ 的近区条件相同，差别只在于远区是否给出 $X^{-I}$ 中额外的几位。由 (1) 对 $X^{-I}$ 取边缘，再用条件总变差公式，
$$
       E_X\|\widetilde Q_I-Q_I\|_{\rm TV}
                                   \le C N^C e^{-c\rho}.
$$
两核相对 $Q$ 的密度分别至多 $\kappa^{-12}$ 与 $\kappa^{-4}$，因为比较远区只用固定八位，近区给定远区后只用固定四位。密度之差用一阶和无穷阶插值，再用 Hölder，有
$$
      \|D_{I,J'}(\widetilde Q_I-Q_I)\|_{p_*,5}
                \le C N^C e^{-c'\rho}\|D_{I,J'}\|_{t,4}.
$$
同理忘掉 $Y$ 后得到 $\widetilde Q_{J'}$ 及相应的误差。因 (4) 和交错投影的边缘公式，
$$
    \begin{aligned}
         \pi_6 B'
             &=\tfrac12\mathop{\rm Alt}_5
                   \sum_{I,J'} D_{I,J'}(\widetilde Q_I-\widetilde Q_{J'})\\
             &=\mathop{\rm Alt}_5
                   \sum_I\left(\sum_{J'} D_{I,J'}\right) Q_I
                                    +O_{p_*}(N^{-\infty})\\
             &=G+O_{p_*}(N^{-\infty}).
    \end{aligned}
$$
末行使用 (2) 和 $Q_I/Q\le\kappa^{-4}$。由[剩余质量的判据](omit.md#剩余的五字质量)即得结论。

## 定量问题

不计大小时，(2) 的代数分解总存在。确实在 $X$ 的每一个字母位置，把有号质量空间写成某一份固定概率张成的直线与总质量零空间的直和，全部位置取张量积。记标号 $S$ 那项在恰好 $S$ 中的位置取零质量空间。于是 $C_I$ 的非零分量只能在包含全部四个指定位置的 $S$ 出现。对每个 $S$，所有 $C_I$ 在此分量的和均为零。任取一组所列位置包含于 $S$ 的索引 $I_0$，将其它 $I$ 的该分量放入 $D_{I,I_0}$，并将其负放入 $D_{I_0,I}$。这就给出精确分解。没有所需索引的 $S$ 上全部置零。

这样的张量投影会同时换掉一大批背景位置，按单字正底和分量数只能直接给体积指数。所需的是 (2) 的略弱于半径指数的费用。尤其，不能由这个代数分解推断真实密度的估计。

本页要求的真实四字分隔可由[两图覆盖](../interior/sphere.md#结论)取得。用 $\rho=N^\delta$，$0<\delta<1/3$ 固定，把该文末节的五处分簇换成至多八处。尺度比固定，试八个尺度即可，所余 $O(\rho)$ 邻域仍小于 $N^{1/3}$。每一条分隔环上有四份完整报告，故同一证明给 (1)。条件 (2) 因而只涉及这张实际球面整字中的有号质量。
