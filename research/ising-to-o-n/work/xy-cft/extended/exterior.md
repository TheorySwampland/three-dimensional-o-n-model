# 无高能磁带时的远外圈和远区全部小盒

**研究推导，待复核。** 接[同一参照的峰](../rarity/peak.md)、[固定律的平移差分解](../trial/flux.md)及[真实一阶和二阶的分开传递](../analytic/remote.md)。用 $p$ 表实际细律，$q$ 表固定磁场上的不动细律，$\mu=(p+q)/2$。$d$ 是同参距离，$1<\rho<2$，$a\ge4$，$\mathscr L=\log(e/d)$，$H=b^k\asymp d^{-\varepsilon}$，$0<\varepsilon<1/(1000(1+a))$。粗层测试 $\Gamma$ 的字母由细层按共同通道生成，所用祖先格胞在 $B_m$，其中 $m=C H\mathscr L$，可增大固定常数。$\pi=\mu(\Gamma)$，$\lambda\ge d^\theta$，$\theta$ 可预取任意小。于是
$$
          d^{\rho+o(1)}\le\pi\le d^{\rho(1-\theta)-o(1)},
                \qquad p(\Gamma),q(\Gamma)\le2\pi .
$$
以下要求[真实访问中的余量](../analytic/puncture.md)，即到两端的对数格长余量比 $\mathscr L$ 大任意固定倍。只要有[非磁三以下的消去](restriction.md)，不要求高能磁带。固定一个正数 $\delta_*$ 小于完整径向的全部非真空能量。取
$$
           R_0=\lfloor d^{-11\rho/60}\rfloor,\qquad
           R=\lfloor d^{-\rho/5}\rfloor .
$$
长度均按细格胞单位计。比原来的 $H^2$ 大很多，但下文的大盒费用只按体积，仍有严格余量。

## 任意外部

存在 $c>0$，不依赖测试，令 $0\le U\le1$ 只读 $B_R$ 以外任意真记录和私有数。在实际侧有
$$
           \boxed{\quad |p(1_\Gamma U)-p(\Gamma)p(U)|
                           \le C d^c\pi .\quad}                      \tag{1}
$$
可取 $c=\rho\delta_*/100$，再按需预定 $\theta<c/10$。对 $q$ 在真磁场及其私有记录上同样成立。外部半径 $R$ 乘任一固定正因子亦然。

在全格真实 $p$ 上，用[二阶起步 (1)](../analytic/remote.md#任意三以下幂)于 $F=1_\Gamma$，先平均私有数，$\alpha=29/10$。从半宽 $m$ 到 $R_0$ 得
$$
               m_{R_0}(F)\le C\{\pi+(m/R_0)^\alpha\sqrt\pi
                                    +(m/R_0)^A+e^{-c_1 T}\}
                             \le C'\pi .
$$
这里壁范数的实际半径乘上细格胞原宽，$T/\mathscr L\to\infty$，$A$ 可取充分大，且 $\alpha(11\rho/60-\varepsilon)>\rho/2$。这一步的目的在于付清最初的平方根损失。在余下的倍率上，按[只扣真空的收缩 (2)](../rarity/pair.md#三段壁传递)对 $F-p(F)$ 传播，幂取 $\delta_*$。该行只要求真空以上的谱隙，证明中的磁模板仅为一，故不需其余低带是磁的。固定倍率尾步只付常数。终壁配 $U$ 用真实一阶受自由参考上盖，得 $C(R_0/R)^{\delta_*}\pi$，即 (1)。

固定参照 $q$ 一侧可以同法取不动场实现的极限。也可以直接用[磁球面低带的任意有限矩](../multiplication/weak.md#固定带以上的预测)对 $F$：固定有限非真空带的每个系数为 $O(\pi^{1-\iota})$，$\iota>0$ 任意固定，另付 $(m/R)^{\delta_*}$。超出该带的部分付 $(m/R)^A\sqrt\pi$ 即可。先取足够大的截止 $A$ 和足够小的 $\iota$ 即得。

## 全部局部费用

在 $B_{10R}$ 中每处放一份非负 $V_i\le1$，只读 $i+B_l$ 的细格及独立私有数，其中 $l\le\mathscr L^{C_0}$。允许每处有 $\mathscr L^{C_0}$ 个候选，求和时计重。对 $P=p$ 或 $q$ 分别要求
$$
                         P(V_i)\le d^{\rho-\varepsilon/4}.           \tag{2}
$$
在实际侧有
$$
 \boxed{\qquad
      \sum_{|i|_\infty\ge m_1} p(1_\Gamma V_i)
                                 \le C \pi d^\varepsilon .
            \qquad}                                               \tag{3}
$$
$m_1=\lceil m d^{-\varepsilon/10}\rceil$。在固定磁场侧甚至有
$$
 \boxed{\qquad
                     \sum_i q(1_\Gamma V_i)
                                \le C\pi d^\varepsilon .\qquad}   \tag{4}
$$
对 (4) 在近处可与祖先通道共用随机数，只须投掉碰 $i+B_{2H}$ 的末位后，剩下部分与本地实验不共用私有数。

证明 (3) 时用 $u=|i|_\infty$ 的二倍档。记 $z=d^{\rho-\varepsilon/4}$。由[互离盒 (3)](../analytic/remote.md#两只互离小盒)在该档逐个上盖，每项至多
$$
     C\big(\pi+\sqrt\pi(m/u)^\alpha+(m/u)^A\big)
        \big(z+\sqrt z(l/u)^\alpha+(l/u)^A\big)+d^{10}.
$$
由 $u\ge m_1$，$A$ 可选到两项余量都是 $O(d^{10})$。每档有至多 $C u^3\mathscr L^{C_0}$ 处，除以 $\pi$ 后四项之和至多
$$
 C\mathscr L^{C_2}
      \left[ R^3 z+\sqrt z R^{3-\alpha}
             + \frac{z}{\sqrt\pi}m^\alpha R^{3-\alpha}
             +\sqrt{\frac z\pi}m^\alpha m_1^{3-2\alpha}\right]
                        \le C'd^\varepsilon .
$$
确实末项的指数至少 $(\alpha-3/2)\cdot2\varepsilon-\varepsilon/8-o(1)$，其余三项都有大于 $\rho/4$ 的指数。

对 (4)，把 $\Gamma$ 投到远离 $i$ 的其余末层字母上，概率仍至多 $C\pi$，由[最后的正底](../rarity/guard.md#两种可丢弃的坏事件)。$V_i$ 至该表距离至少 $c H$。在固定磁场的两侧，磁球面低带有任意有限阶矩，故联合概率至多
$$
      C_\iota (z\pi)^{1-\iota}
                   + C_A (l/H)^A\sqrt{z\pi}.
$$
用内外两个球芽的条件平均各付一次低带系数，或等价地在连续场中对外端作反演。取 $\iota$ 充分小，$A$ 足够大，乘上 $O(R^3\mathscr L^{C_0})$ 即证。

## 费用的取法

以 $\mathscr L$ 的固定幂为所有局部层截断。检查半宽至多 $\mathscr L^{C_0}$ 的局部概率比是否落在 $[1/2,2]$，相应失败概率在两侧均至多 $d^{\rho-o(1)}$，由[共同参照步](../rarity/peak.md#同一参照下的任意对数长度)。[平移差 (4)](../trial/flux.md#在有限表上准确消去平移差)的例外集在通过概率比时也有 (2)。对其中的 $\Pi_L^q W$ 取截幅 $\min(1,|\Pi_L^q W|)$，只在通过局部概率比时计算，亦有 (2)，只需预选 $\gamma_0>\rho-\varepsilon/8$。在 (3)–(4) 可用这些**截幅本身**，不必另给每个位置相同的小阈值。

大盒上的总变差仍是小量。用[多尺度覆盖 (2)](../equator/sparse.md#结论)，对 $r\le 20R$，得
$$
              d_{\rho,B_r}^\rho\le C(1+R^3)d^{\rho-o(1)}
                                  \le d^{2\rho/5-o(1)} .
$$
这一步不能直接把 $r=R$ 代入带有大权 $(1+r)^{a\rho}$ 的粗式。特别大盒及其任一外部子表上总变差至多 $d^{2/5-o(1)}$，任一局部费用的普通期望在全盒求和仍是 $O(d^{2\rho/5-\varepsilon/4-o(1)})$。若某个坏外圈事件在两侧普通概率已经为 $O(d^\eta)$，其在 $\Gamma$ 下便至多 $C(d^\eta+d^c)$，直接由 (1) 得到。

因此这些输入不要求实际侧高磁带的条件，只剩实际侧半宽 $m_1$ 内的局部项未由本页控制。这里的 $m_1$ 是 $H$ 略大的幂次，并非要求对此大盒作一次统一的条件概率比较。
