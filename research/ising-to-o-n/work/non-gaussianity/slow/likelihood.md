# 任意多项式概率的读数对稀疏报告的相对影响

**研究推导，待复核。** 采用[稀疏报告 (1)](reading.md#结论)的三维周期磁化率端点、$N=3,4$、时钟上指数 $p<2$、大参数 $R$ 及至多 $C\log R$ 份剂量。允许两个振幅块 $A,B$ 各为一或二维。每份累计剂量支在半径 $S\le R$ 的盒 $D$，逐点至多 $C/m_S$，满足
$$
          m_S\ge R^{2\sigma},\qquad
          \sqrt{S^3 Y_S}\le R^{o(1)}m_S
$$
对某个固定 $\sigma>0$ 一致成立。不需磁场 Wick。这次允许任意弱的格点腿，只要所用密度有多项式上界。

## 结论

在真自旋、振幅及任选的额外随机性上给非负读数 $F$，要求给定振幅 $a$ 后它和报告噪声独立。设
$$
                 \mathbb E F=1,\qquad 0\le F\le R^{C_0}.
$$
例如可取概率至少 $R^{-C_0}$ 的事件指示除以自身概率。以 $\mathbb E_t$ 表给定此前全部报告的条件均值。令 $Z_t=\mathbb E_t F$，这也是先按 $F$ 倾斜后相对真空的报告密度。则存在 $\gamma>0$，对任意 $M<\infty$ 有常数 $A_M$，使得
$$
       \boxed{\qquad
          \mathbb E\sup_t |Z_t-1|^2\le R^{-\gamma},\qquad
          \Pr\{\sup_t Z_t>A_M\}\lesssim_M R^{-M}.
          \qquad}                                                  \tag{1}
$$
常数允许依赖 $C_0$，充分大周期图的门槛在选好 $R,M$ 后指定。第二式可以同时用于任意预定的多项式多份读数，仍允许多项式代价的额外筛选。

若还有一致的
$$
        \mathbb E_t(F a_i)\ge c\, Z_t \mathbb E_t a_i               \tag{2}
$$
于所有报告位置及一切累计表、势和计数，$c>0$，则可在 (1) 第二式中同时要求 $\inf_t Z_t\ge A_M^{-1}$，即下越的概率也至多 $O_M(R^{-M})$。下面给出普通弱磁腿的直接应用。这里没有把两向常数比较写成任意高概率的趋一。

## 后验下任意实权的高矩

在[振幅协方差](covariance.md#小盒中的任意外部)中选 $\alpha=\sigma/30$，令 $\omega>0$ 充分小，使
$$
            \omega<\alpha(2-p)/2,\qquad 3\alpha+\omega<\sigma/4 .
$$
取 $l=\lfloor R^\alpha\rfloor$，按该页对剂量盒中所有点使用 $i+Q_{2l}$ 的局部计数上界。对任何固定偶数 $k\ge2$，除概率 $O_M(R^{-M})$ 以外，全部时刻、所有剂量盒、支在各自盒中的任意实权 $h$ 同时满足
$$
     \boxed{\quad
         \big\|h\cdot(a-\mathbb E_t a)\big\|_{k,t}
             \lesssim_{M,k} R^{-\omega/4}\sqrt{m_S}\,\|h\|_2 .
          \quad}                                                   \tag{3}
$$
左侧是当前后验下的 $k$ 阶范数，右侧是系数的计数二范数。允许看完报告再选 $h$。

先证任意子集 $I\subset D$，记 $A_I=\sum_{i\in I}(a_i-\mathbb E_t a_i)$。后验有振幅 FKG，$A_I^{k-1}$ 递增，所以
$$
     \mathbb E_t |A_I|^k
         \le\mathbb E_t[A_D A_I^{k-1}],\qquad
     \|A_I\|_{k,t}\le\|A_D\|_{k,t}.
$$
对整盒用[原始二荷矩](../../large-charge/tensorhardy.md#结论)及 Doob，得到
$$
            \sup_t\|A_D\|_{k,t}\lesssim R^{\omega/4} m_S            \tag{4}
$$
除概率 $O_M(R^{-M})$ 以外。确实先以原始均值中心化，给出条件后再中心化至多多一倍。先验任意固定高阶的范数为 $O(\sqrt{S^3Y_S})$，故 (4) 的幂次余量可吸收所需全部并集。

对较小的 $I$，在同一后验上加权 $\exp(u A_I)$，$|u|\le R^{-\sigma/4}$。每个点 $i\in I$ 的振幅均值改变至多 $C_M R^{-\omega}$。事实上在 $i+Q_{2l}$ 内新增对数权的振幅至多 $C R^{3\alpha-\sigma/4}$。盒外允许一般逐点振幅权，由[局部计数比较 (4)](covariance.md#小盒中的任意外部)对有无此加权的两份均值都取同一参照值即可。于是
$$
    \log\mathbb E_t e^{u A_I}\le C_M |u|\,|I|R^{-\omega},\qquad
    \|A_I\|_{k,t}\lesssim_{M,k} |I| R^{-\omega}+R^{\sigma/4}.
$$
后一式取两个极端 $u$ 的指数尾积分。与平凡界 $|I|$ 及 (4) 合用，
$$
 \begin{aligned}
  \|A_I\|_{k,t}
     &\lesssim_{M,k}
       \min\{|I| R^{-\omega},R^{\omega/4}m_S\}
                       +\min\{|I|,R^{\sigma/4}\}\\
     &\lesssim_{M,k} R^{-3\omega/8}\sqrt{m_S |I|}.
 \end{aligned}
$$
末行对两个最小值分别用几何平均，再用 $m_S\ge R^{2\sigma}$。对一般 $h$ 分正负部分，归一到 $\|h\|_2=1$，按阈值 $u\in[0,1]$ 积分。因 $|D|\lesssim R^3$，
$$
           \int_0^1 \sqrt{\#\{i:|h_i|>u\}}\,du
                     \lesssim \sqrt{\log(2R)} .
$$
确实 $u<R^{-2}$ 平凡估计，其余对 $u^{-1/2}$ 与 $\sqrt{u\#\{|h|>u\}}$ 用 Cauchy。吸收对数即得 (3)。这一高矩只用一份整盒读数和小盒报告数来判别好事件。

## 有界相对跳幅

先取每份剂量内部同步的读法。令 $\bar a_i=\mathbb E_{t-}a_i\gtrsim1$，$d_i=\operatorname{Cov}_{t-}(F,a_i)/\bar a_i$ 为 $Z$ 在点 $i$ 的跳幅，见[报告鞅](reading.md#先控二次变差)。由非负性，$|d_i|\le C Z_{t-}$。取固定充分大偶数 $k$，由 Hölder 对偶及 (3)，在好时段有
$$
   \Big(\sum_{i\in D}\bar a_i d_i^2\Big)^{1/2}
        \lesssim_{M,k} R^{-\omega/4}\sqrt{m_S}
                              R^{C_0/k} Z_{t-}^{\,1-1/k}.
$$
取 $C_0/k<\omega/16$。在好条件首次失效时停止，停止的最后一跳用跳前资料。因各份剂量内同步，按各盒积分得到
$$
               \int\sum_i v_i(t)\bar a_i
                    \frac{d_i^2}{(1+Z_{t-})^2}\,dt
                           \le R^{-\omega/4} .                     \tag{5}
$$
这里 $v_i(t)a_i$ 是给定振幅时的报告速率，常数及 $O(\log R)$ 份的因子已吸收。

对停止鞅令 $H=\int dZ/(1+Z_-)$。有
$$
         \log(1+Z_t)-\log 2\le H_t,\qquad
                     |\Delta H|\le C .
$$
首式把每个 $\log(1+x)$ 用 $x$ 上控。给定任意 $\lambda>0$，以 $e^x-1-x\le x^2 e^{|x|}$ 控制跳跃补偿，按[有界跳跃的指数](reading.md#终端与任意读取次序)对 (5) 使用指数超鞅，得
$$
       \Pr\{\sup_t H_t>A\}
           \le \exp\{-\lambda A+\lambda^2 e^{C\lambda}R^{-\omega/4}\}.
$$
取 $\lambda=c_1\log R$、$c_1>0$ 充分小，最后取 $A$ 充分大，得到 (1) 的第二项。对 $Z$ 再停到这一固定上界，由 (5) 的平方补偿和 Doob 得到一次 $O_M(R^{-\omega/4})$ 的平方极大估计。回到原历程只须在例外事件用 $Z_t\le R^{C_0}$，可将 $M$ 预先取得足够大，故得 (1) 首式。

若有 (2)，改用 $\widehat H=\int dZ/Z_-$，先停到 $Z$ 低于某个待选的固定 $\tau>0$。式 (5) 只多一个依赖 $\tau$ 的常数。并且 $-1+c\le\Delta\widehat H\le C$。对 $-\log Z$ 的跳跃指数，函数 $(1+x)^{-\lambda}-1+\lambda x$ 在这个区间上至多 $C_c(1+\lambda)^2 e^{C_c\lambda}x^2$，由二阶 Taylor 即得。因此同一补偿证明给
$$
      \Pr\{\inf_t Z_t<\tau\}
       \le \exp\big\{-\lambda\log(1/\tau)
          +C_{c,\tau}(1+\lambda)^2 e^{C_c\lambda} R^{-\omega/4}\big\}
$$
另加好事件失败的概率。仍可先取 $c_1$，再取 $\tau$ 足够小。

上述每项终端估计只用累计剂量。转到任意确定读法时，平方估计直接用 Doob。对高尾用 $(Z_t-A_M)_+$ 的次鞅极大不等式，终端期望用 $R^{C_0}$ 和任意负幂尾。对低尾用 $(A_M^{-1}-Z_t)_+$。预留负幂并略放宽阈值，即得相同结论。

## 弱磁腿与路径

例如在 $B$ 块令
$$
      F(a)=\frac{\mathbb E[Y_wY_f\mid a]}{\langle Y_wY_f\rangle}
$$
其中 $Y$ 是 $B$ 的实轴，$w,f$ 非负且总权为一，分母至少 $R^{-C_0}$。此处 $w,f$ 都允许是真点，也不要求与报告点分离。则 $F\ge0$，且满足 (2)。

事实上固定其它振幅，写 $r_i=1-a_i$。将 $r_i$ 缩至 $r_i/2$ 时，两腿角度读数连同显式半径在内至多损失固定倍数。对两端位置先固定，把 $B$ 的实色分子按边重数展开。在 $i$ 的总次数 $d_i$ 含两端标签，缩小后的分子每项多因子 $2^{-d_i/2}$。在这些非负项的权下 $d_i$ 有统一一阶矩。确实给定各分量绝对值及边数奇偶，边数按有界参数的 Poisson 条件奇偶来取，见[移动单个实标签](../twoplane/current.md#移动单个实标签)。用 Jensen，分母在缩小时不增。又同轴两腿读数随 $r_i$ 不减，故 $r_i\ge1/2$ 时至少为最大值的固定比例。无计数或计数有界时，给定其它振幅后 $1/4\le a_i\le1/2$ 概率有正下界，由单点 Beta 比较即可。再增加计数只会把乘有 $F$ 的后验中 $a_i$ 的均值推高。因此 $\mathbb E_t(Fa_i)\gtrsim Z_t$。

也可把 $F(a)$ 的分子换成给定振幅后该块普通桥上任意 $[0,1]$ 读数的未归一质量，分母换成它的原始总质量。只要后者至少固定负幂，(1) 就成立，因为未归一质量至多为常数。对任意筛选，(2) 需另证。若取读数为 $e^{-T(u)}$，则由[去掉同点复返](erase.md)仍有 (2)，允许任意非负剂量，包括硬避开。
