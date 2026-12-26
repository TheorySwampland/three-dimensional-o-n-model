# 分段换形的法向指数与平面积分

**研究推导，待复核。** 取三维 $\beta_\chi$ 自由 XY 的一份伸缩协变磁极限，分量协方差 $\delta_{ab}|x-y|^{-q}$，无接触，$1<q=2\Delta<2$。使用[原格整层的可逆性](../../ising-ii/plane.md#整层-markov-性)和极限场的欧氏对称。以下允许任意多个互离的法向区间，区间之间可换测试中心、模板、指数参数。对同一法向上的全部区间，只付**分段数**的指数。并不要求极限磁场是 Markov 场。

## 一个分段指数

以 $s$ 表物理小窗宽度。设
$$
             A(x)=\mathcal A\big(s^\Delta\Phi(x+s\,\cdot)\big)
$$
取值于单位球，模板 $\mathcal A$ 仅依赖固定半径 $C_0$ 内磁场，且
$$
           \mathcal A(\Psi\circ R)=R^{-1}\mathcal A(\Psi)
                              \quad(R\in O(3)).
$$
只需模板是有界连续磁窗函数或其有界权积分，平移与空间积分可由有限柱函数按矩逼近。各模板有相同支撑上界。对任一单位法向 $\omega$，在 $x=t\omega+u$、$u\perp\omega$ 上作积分
$$
        B(t)=\int_{\omega^\perp} f_t(u)\,\omega\cdot A(t\omega+u)\,du .
$$
模板和实切向权 $f_t$ 均可随 $t$ 分段恒定，$\|f_t\|_1$ 有固定上界。对固定一段，$B(t)$ 是同一板读数的法向平移，关于本板中面反射为奇。

若 $a(t)$ 为紧支的实分段常数，$a$、模板及切向权合计用 $b$ 段，空白段不计，则
$$
      E\exp\left(\int a B\,dt-C s\int a^2 B^2\,dt\right)
                                                        \le 4^b .     \tag{1}
$$
这里不要求 $a$ 的大小有共同界。取板宽 $h=(2C_0+2)s$，随机平移步长为 $h$ 的格表。积分是格和乘 $h$ 再平均，故由 Jensen 只需对每张格表给出同一上界。固定该表，在原格将板宽和中心同步取整。以一板两端的真实整层为 $\sigma_0,\sigma_1$，对相应格表参数 $a$ 用转移核
$$
           T f(\sigma_0)=
              E[e^{ha B-h^2 a^2 B^2/2} f(\sigma_1)\mid\sigma_0].
$$
按[可逆转移的数值半径](../concentration/resolvent.md#一次转移的数值域)，对任一复单位向量 $f$，$|\langle f,T f\rangle|\le1$。用的是反射对称和 $e^{-x^2/2}\cosh x\le1$。因此 $\|(T)^j\|\le4$ 对所有 $j\ge1$ 成立。确实 $\langle f,(1-zT)^{-1}f\rangle$ 在单位盘实部非负，故其非常数 Taylor 系数的模至多二，再极化即可。沿连续相同的一段取幂，在段间乘算子，空白处是收缩。得 (1)，可取 $C=h/(2s)$。格距极限只在有限板表上作，取格点坐标轴为时间后在连续场共同旋转即可。有限切向求积和模板可先取反射奇部，故取整时仍有精确奇性。一般可积切向权按有界性和有限求积传递。

还可对每一个互离的区间取
$$
                    a(t)=c_j w_j(t),\qquad |w_j|\le1
$$
其中 $c_j$ 为任意实数。设 $w_j$ 分正负号、再按 $2^{-l-1}<|w_j|\le2^{-l}$ 分档。每档按任意阈值截取绝对值的上水平集，设所有区间、符号、各档的最大分段数之和至多 $b_0$。这里只用有限档，低于绝对值阈值的部分先去掉。若模板和切向权在各区间内的额外跳点总数为 $b_1$，则
$$
    E\exp\left(\sum_j c_j\int w_j B_j\,dt
                    - C' s\sum_j c_j^2\int w_j^2 B_j^2\,dt\right)
                                           \le 4^{b_0+b_1}.          \tag{2}
$$
在一档内将权随机换成带原符号的档上限或零，保持均值，整档用同一个均匀阈值。二阶矩至多原平方的两倍，故先按 Jensen 再用 (1) 即可。跳点只计一次，因各档的保留区间彼此不交。端点在积分意义下可忽略。

## 位置、模板和掩膜

写
$$
             L=1+\log(1/s),\qquad p=s^{-1}L^{-100},
             \qquad R=100\sqrt L .
$$
以下 $s$ 充分小。取至多 $s^{-C_1}$ 个模板，$C_1$ 固定。对每个方向另准许一族掩膜 $0\le\varphi_\omega(x)\le1$，共同用至多 $\exp(o(p))$ 个标号。对每个标号及方向，掩膜是 $t$ 的分段常数，以 $u$ 的函数为值，跳点数一致为 $o(p)$。所有选择先固定，关于方向可测。令
$$
 G(x)=e^{-|x|^2/2},\qquad
 F_\omega(x)=G(x)\varphi_\omega(x) A(x),\qquad
 \mathcal R_\omega f(t)=\int_{\omega^\perp} f(t\omega+u)\,du .
$$
用 $K_\ell(x)=(2\pi\ell^2)^{-3/2}e^{-|x|^2/(2\ell^2)}$。对 $z\in Q_R$ 取网格间距至多 $s^{40}$ 的均匀网，网点总数为 $s^{-O(1)}$。取所有 $s L^{30}\le\ell\le1$ 的二幂。置
$$
 \begin{aligned}
 m_{\ell,z,\omega}&=\int K_\ell(x-z)\,\omega\cdot F_\omega(x)\,dx,\\
 V_{\ell,z,\omega}&=\ell\int
       |\mathcal R_\omega(K_\ell(\cdot-z)\,\omega\cdot F_\omega)(t)|^2dt .
 \end{aligned}
$$
若某个模板满足
$$
          |m_{\ell,z,\omega}|>L^{-1}\sqrt{V_{\ell,z,\omega}}+s^{10}, \tag{3}
$$
就把该网点的区间 $[\omega\cdot z-R\ell,\omega\cdot z+R\ell]$ 选出。以下固定 $\ell$ 与掩膜标号时各个网点可用不同模板。

另对 $|\xi|\le s^{-1/8}$ 的同样精度有限频率网，定义
$$
       m_{\xi,\omega}=\int e^{\mathrm i\xi\cdot x}
                              \omega\cdot F_\omega(x)\,dx,\qquad
       V_{\xi,\omega}=\int
             |\mathcal R_\omega(e^{\mathrm i\xi\cdot(\cdot)}
                                  \omega\cdot F_\omega)(t)|^2dt .
$$

**联合结论。** 除去概率至多 $e^{-p}$ 的事件，以下两条对除球面概率至多 $e^{-p}$ 以外的每个方向同时成立。

* 对每个掩膜、每个 $\ell$，由 (3) 选出的区间中任意不交子族大小至多 $C p s L^2/\ell$。
* 对每个掩膜、每个模板、每个频率网点，
  $$
              |m_{\xi,\omega}|\le C\sqrt{ps}\sqrt{V_{\xi,\omega}}
                                                  +s^{10}.          \tag{4}
  $$

## 选择互离区间

固定方向。对任一 (3) 的候选，法向权可取
$$
    w(t)=e^{-t^2/2-(t-\omega\cdot z)^2/(2\ell^2)}
                     \mathbf1_{\{|t-\omega\cdot z|\le R\ell\}} .
$$
余下的切向高斯乘掩膜，用 $\ell^{-2}$ 作前系数并计入固定常数。于是
$$
       U=\int w B,\qquad V=\int w^2 B^2
$$
分别为 $\ell m_{\ell,z,\omega}$ 和 $\ell V_{\ell,z,\omega}$ 截去高斯尾后的值。尾均至多 $\ell s^{50}$。$w$ 只有 $O(L)$ 档，各档截后的段数有共同上界。若 (3) 成立，则 $|U|\ge c\ell s^{10}$，$U^2\ge c\ell L^{-2}V$，并且 $V\ge c U^2/(R\ell)$。在 (2) 中可从正负二幂 $\{c:\ s^{40}\le|c|\le s^{-40}\}$ 中选一项，使
$$
                    c U-C' s c^2 V\ge c_2\ell/(sL^2).
$$
只须向下取距 $U/(2C'sV)$ 绝对值最近的二幂并保留符号。

若有 $j$ 个互离区间同时满足 (3)，先选网点、相应模板、上述参数，合计至多 $\exp(C j L)$ 种。对每个掩膜，由 (2) 有概率上界
$$
                 \exp\left(-c_2 j\ell/(sL^2)+C j L+o(p)\right).
$$
因为 $\ell/s\ge L^{30}$，在 $j>C p s L^2/\ell$ 时可将此数压到 $e^{-4p}$。只须取超过右端的最小整数。网中有界多个多项式费用、全部尺度和所有掩膜都可以求并。

对于 (4)，法向权取 $e^{-t^2/2}$ 乘 $\cos(t\omega\cdot\xi)$ 或 $\sin(t\omega\cdot\xi)$，限在 $[-R,R]$，去掉绝对值小于 $s^{60}$ 的部分。切向复指数同样分成余弦、正弦。若 (4) 失效，四项中有一项的 $|U|\ge c s^{10}$，且 $U^2\ge c C^2 ps V$，因为每项 $V$ 至多完整的 $V_{\xi,\omega}$。每档截后至多 $C'(1+R|\xi|)$ 段，实三角因子在相邻零点之间有凹的绝对值对数，乘法向高斯仍然如此。故 $b_0=O(L(1+R|\xi|))=o(p)$。选同样的二幂参数，取 (4) 中 $C$ 足够大，概率上界仍可压到 $e^{-4p}$。对所有有限选择取并后，两类失败在固定方向的概率合计至多 $e^{-3p}$。最后对球面作 Fubini 及 Markov 即得联合结论。
