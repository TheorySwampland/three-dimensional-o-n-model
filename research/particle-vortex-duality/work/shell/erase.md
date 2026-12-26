# 按横向方差选真实普通桥，保留大部分柱曲率

**研究推导，待复核。** 把[指定直配的角代价](cost.md#给普通直配)同磁窗的严格次二次矩合用。在假想无界曲率的图中，可用少量真实普通桥同时压低预定多枚窗口的横向方差。选择下一枚窗口可以依赖已抽路径。与[按响应启用根时钟](../../../ising-to-o-n/work/xy-cft/arm/active.md)不同，这里先处理方差，再在磁化半径上同时处理一阶磁矩和撤场方差。下文没有假设删过路径以后的横向核逐次下降。

## 一份有限图估计

取非负场 $h=u+v$，$T=K_h(u,v)>0$。有 $m$ 枚非负测试 $f_i$，已各按自己的磁单位放大。设原图满足
$$
        m_h(f_i)\le W,\qquad
        \|Y_{f_i}\|_{2k,0}\le C_0 k^\theta
          \qquad (k\ge1),\qquad
        0\le\theta<1/2,\quad \delta=1-2\theta .
$$
$0$ 表撤场。测试的支撑可重叠，$W$ 可大。当前图上若有 $V_i=K_h(f_i,f_i)>\varepsilon$，选其中一枚，按 $V_i$ 归一抽一条 $f_i\to f_i$ 的真实横向路，扣除其实际时间。以 $N$ 表全部 $V_i\le\varepsilon$ 前的抽取步数。

存在只依赖 $C_0,\theta$ 的常数 $C$，对 $n\ge m$ 有
$$
 \boxed{\qquad
        \Pr(N\ge n)\le
                 \left[\frac C\varepsilon(m/n)^\delta\right]^n .
 \qquad}                                                            \tag{1}
$$
设 $0<\varepsilon\le1$，$p$ 为真正停下时的余振幅。于是
$$
 \boxed{\begin{aligned}
       \mathbb E N &\le C m\varepsilon^{-1/\delta},\\
       0\le T-\mathbb E T^p
                 &\le C m W^2 \varepsilon^{-(1+\delta)/\delta},\\
       K_h^p(f_i,f_i)&\le\varepsilon\quad(1\le i\le m)
                             \qquad\text{逐份}.
 \end{aligned}}                                                      \tag{2}
$$
在截断步数 $n$ 内另有[曲率损失的指数尾](cost.md#角曲率的尾部)，取 $B=nW^2/(2\varepsilon)$，未停例外用 (1)。特别当 $mW^2/T$ 趋于零，取任意 $0<\gamma<\delta/(1+\delta)$ 及 $\varepsilon=(mW^2/T)^\gamma$，可同时有全部方差趋零、$T^p/T\to1$ 依概率成立。若 $W=0$ 可任取正的 $\varepsilon$。

## 只按各窗的抽取次数求和

对单一测试 $f$，从任何已有余图起连续取 $k$ 条 $f\to f$ 真实路，暂不除每次的横向质量。总质量恰为
$$
       \frac{\langle Y_f^{2k}\rangle_{p,h}}{(2k-1)!!}
                    \le \frac{\langle Y_f^{2k}\rangle_{1,0}}{(2k-1)!!}
                    \le (C k^{-\delta})^k .                         \tag{3}
$$
所有显式横腿只能互相配对，标号配偶等权，固定一种配偶后依次抽路即可。撤场由[逐路比较](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，恢复振幅可在零场展开偶次磁矩后用 Ginibre。

在 $N\ge n$ 上，所有实际归一的逆因子至多 $\varepsilon^{-n}$。固定各窗被抽次数 $k_i$，$\sum k_i=n$。去掉这些逆因子后，只须按窗口编号从小到大、每一窗口内仍按原次序作未归一抽取，**不乘多项式展开中的排列数**。理由如下。

给每个窗口预留 $k_i$ 个有次序的槽，存该窗口的步列和每次绝对停留。对任一固定的交错次序，未归一联合测度相同。由[多桥的绝对时间](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)，各点时间只受总上限约束，步权、两端测试权的乘积与次序无关，配分比逐段相消。也可在同一张表上预先给全部标签指定配偶后按任一次序读取。现在给定这些槽的资料，第一次取哪枚窗口由初图决定，读出该窗口第一槽后，下一选择也已确定。递推至第 $n$ 步，至多有一种交错次序符合全部选择及启用条件。若使用额外随机数先将其固定。因而不同交错次序的选择事件互斥，可一次丢掉限制。

逐组使用 (3)，所得上界为
$$
       \varepsilon^{-n} C^n\prod_{i:k_i>0} k_i^{-\delta k_i}
                      \le [C\varepsilon^{-1}(m/n)^\delta]^n .
$$
次数向量至多 $\binom{n+m-1}{m-1}\le4^n$ 种，得到 (1)。注意这里按 $n/m$ 取单窗幂次，$m$ 可以随图增长。求和即得步数上界。选定 $i$ 后，在当前图对[直配代价 (2)](cost.md#给普通直配)按两端测试积分。单步条件平均曲率下降至多
$$
       \frac{\langle z_{f_i}^2\rangle_{p,h}}{2K^p_h(f_i,f_i)}
                \le \frac{m_{p,h}(f_i)^2}{2\varepsilon}
                \le \frac{W^2}{2\varepsilon} .
$$
末步用 Ginibre。逐步求和得 (2)。

## 正下密度的原格母步

取[母尺度的严格矩界](mother.md#结论)，$R=2^j$，$j\in\mathcal A$。在标准柱**全部中面** $P$ 取均匀概率 $f$，$a_R^2=X_R/R^3$。此处无需全格距极限。由[同一柱的一臂](mother.md#对同一根柱的两个上界)有
$m_h(f)\le W_R\lesssim a_R(1+T)^\theta$，因为中面每一点增边到无限平板后仍至多 $W_R$。故 (2) 可取 $m=1$、测试 $f/a_R$、$W=C(1+T)^\theta$。

若其中 $T=T_R\to\infty$，任取 $0<\lambda<\delta^2/(1+\delta)$。可以只在中面放普通端，抽取至多 $C T^{\lambda/\delta}$ 条路，以趋于一的概率同时做到
$$
 \boxed{\qquad
       T^p/T\to1,\qquad
       \sup_{|b|\le f}K_h^p(b,b)\le a_R^2 T^{-\lambda}.
 \qquad}                                                            \tag{4}
$$
这里用 $K^p_h$ 逐项非负，$b$ 可在看过余图后选且可有号。取 $\varepsilon=T^{-\lambda}$，(1) 在上述步数上给指数小的未停概率。故 (4) 给出一个反向判据。若在该批母步上，经过这么多条普通桥以后，只要 $T^p\ge T/2$，仍以一致正概率保留中面方差的固定比例，则原柱曲率有界。证明该保留量仍是缺口。

## 磁化半径上的多窗

再假设临界非零全格距磁极限。用[有限中面](collar.md#结论)的 $w=W_R\asymp a_s$、$s\le R/1000$。对中面上预定的 $m$ 枚边长 $s$ 的方块，各取均匀概率 $f_i$。由[面窗增压](../../../ising-to-o-n/work/xy-cft/arm/spread.md#结论)，在 $f_i/a_s$ 单位可固定 $\theta<1/2$，并可取 $W=C$。不要求方块远离自由侧壁。若 $T/m\to\infty$，则以趋于一的概率仅用 $o(T)$ 条路得到 $T^p/T\to1$ 及
$$
        K_h^p(f_i,f_i)\le\varepsilon a_s^2,\qquad
                  \varepsilon=(m/T)^\gamma,
                    \qquad 0<\gamma<\delta/(1+\delta).
$$
同一份余图上，任取 $0<\alpha<D_2-2\Delta$，还有
$$
 \boxed{\quad
    (m_{p,h}(f_i)/a_s)^2+G_0^p(f_i,f_i)/a_s^2
         \lesssim \varepsilon^{\alpha/(2+\alpha)}+s^{-\alpha}
                    \qquad(1\le i\le m).
 \quad}                                                              \tag{5}
$$
$G_0^p$ 是撤场复二点。确实，把各方块细分为边长 $\asymp l$ 的小方块，均匀概率写成相应概率窗的凸组合。由纵向协方差非负，
$m_{p,h}(x)m_{p,h}(y)\le K_h^p(x,y)+\langle z_xz_y\rangle_{p,h}$。在每个子块上平均，再以子块面积比例加权并用 Jensen，得
$$
       m_{p,h}(f_i)^2\lesssim
          (s/l)^2 K_h^p(f_i,f_i)+w^2(l/s)^\alpha .
$$
第二项由 Ginibre 恢复边和[原柱同面点裂](same.md#在同一张平面上点裂)。取 $l=\lceil s\varepsilon^{1/(2+\alpha)}\rceil$。最后由 Ginibre 及同号腿上界有 $G_0^p(f_i,f_i)\le 2K_h^p(f_i,f_i)+m_{p,h}(f_i)^2$，即得 (5)。

特别取 $m\asymp(R/s)^2$ 覆盖整张中面。[访问数加权的一次逆矩](unmarked.md#包含侧壁的整张中面)若无界，沿发散子列必有以上同一份余图对覆盖的全部方块同时成立。这里压低的是有限条实际路留下的图。尚未证明这类图无法承载原曲率的绝大部分。
