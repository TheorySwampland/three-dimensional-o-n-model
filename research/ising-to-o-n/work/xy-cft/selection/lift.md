# 只在补片上要求一次不变

**研究推导，待复核。** 使用[单槽变化 (1)](channel.md#任意一槽的局部仪器变化不贡献极限导数)中的三处精度，$0<\varepsilon\le1/4$，$\delta=\varepsilon/(1+\log m_X)$。本页不要求局部变化本身由有界算子给出。只需在真空向量的一阶变化上检验一个对易子条件。还将等距列的算子范数换成它作用于真空后的范数和一份分支条件信息。

## 允许的变化

选 $X,Y,Z$ 之一，记所在片代数为 $M$。该槽的等距实现为
$V:\mathcal H\to\mathcal K\otimes\mathcal H$，$\mathcal K$ 含有限输出及其私有辅助槽，矩阵块在 $M$ 中。写 $u=V\Omega$。任取 $b\in\mathcal K\otimes\mathcal H$，满足
$$
      \boxed{\qquad
             \operatorname{Re}\langle b,(1\otimes R)u\rangle=0
                  \quad\text{对所有 } R=R^*\in M'.
             \qquad}                                                \tag{1}
$$
对 $|b\rangle\langle u|+|u\rangle\langle b|$ 读出所选槽，另两槽依原仪器在物理分量上读取，所得联合矩阵记为 $\dot\rho_b$。若 $b=K\Omega$ 且 $V^*K+K^*V=0$，则 (1) 由对易性成立。这里要求的是**整份对易子**，仅有另两枚有限输出的一阶边缘为零未必给 (1)。

取 $b\ne0$，置 $v=b/\|b\|$。若选 $X$，令
$$
       B_v=I_v\big((\mathcal B(\mathcal K)\bar\otimes A):Y\mid D\big),
$$
即保留另一个测量端 $Y$ 的实际有限输出，但这次不测 $A$，并将私有辅助槽也交给 $A$。若选 $Y$ 则交换两侧。取 $Z$ 时置 $B_v=0$。有
$$
 \boxed{\qquad
       |\partial I_\rho(X:Y\mid Z)(\dot\rho_b)|
           \le C\|b\| \sqrt{\varepsilon
             [\,\log(e/\varepsilon)+\mathcal C+B_v\,]} .
      \qquad}                                                       \tag{2}
$$
$\mathcal C=I(A:B\mid D)$。测量端的 $B_v$ 也可换成其减去在 $v$ 上仅保留该端既定输出、条件片仍不测时的条件信息。后者不大于 $B_v$。这里所有公式以相应的全矩阵因子读取有限输出，特别 $B_v$ 总不超过对端有限矩阵阶数的对数乘二。

## 全片与有限输出的差

先以 $X$ 为变更端。把 $Y$ 的等距列作用到一份任意单位向量 $\xi\in\mathcal K\otimes\mathcal H$ 上，得到读出矩阵因子 $F$ 和余部 Hilbert 空间上的纯态。记 $P=1\otimes D$，$Q=\mathcal B(\mathcal K)\bar\otimes AD$，两代数在余部上均对 $Y$ 的辅助槽张量恒等。写 $Q'$ 为余部上的对易子。由[有限矩阵与互补代数 (1)](../pulserow/complement.md#两行的正交分解)，
$$
 \begin{aligned}
     \mathcal B(\xi)
       &=I(F:Q)-I(F:P)\\
       &=2S(F)-I(F:Q')-I(F:P).
 \end{aligned}                                                       \tag{3}
$$
此处 $\mathcal B(\xi)$ 表 $B_v$ 中把 $v$ 换成 $\xi$ 的量。$Q'$ 在 $\mathcal K$ 上为恒等，其他部分是 $AD$ 的对易子及 $Y$ 的辅助槽。将 (3) 右端中的全部读取拉回 $Y$ 的等距以前，每个矩阵元都在 $1\otimes A'$ 内。故 $\mathcal B(u)$ 就是原真空的 $I(A:Y\mid D)$，至多为 $\mathcal C$。对
$$
                        \xi_t=(u+t v)/\sqrt{1+t^2}
$$
右端各态都恰是 $u,v$ 两个态按 $1,t^2$ 混合，因为 (1) 对全部自伴元成立，复线性延拓可用于矩阵元。

两态混合后的普通互信息与混合前平均相差至多标号熵。这由[有限端的标号界](../copy/purity.md#有限参考与原格切分)得到，另一端可以是无限维代数。$S(F)$ 也有相同的误差上界。于是
$$
          (1+t^2)\mathcal B(\xi_t)
                 \le\mathcal B(u)+t^2 B_v +C t^2\log(e/|t|) ,
                                      \qquad 0<|t|\le1/2.           \tag{4}
$$
另外，若将 $Q$ 中的全部变更端仅换成该端输出矩阵，(3) 第一行的值只能降低，因为第一项普通互信息降低、第二项不变。

回到[补全给定槽 (4)](channel.md#先把给定片补全)。同样选 $J_N$，只把变化后的向量换成 $\xi_t$，选择时同时包括状态 $v$。每一次均只需对若干固定输入作共同有限矩阵逼近。用 $f_N(t)=I_{\xi_t}(X:Y\mid J_N)$，输出 $X$ 直接按 $\mathcal K$ 中相应因子读取。由 (4) 和刚才的单调性，
$$
        \limsup_N (1+t^2)\max_\pm f_N(\pm t)
                    \le\mathcal B(u)+t^2 B_v+C t^2\log(e/t).
$$
在 $t=0$ 有 $\lim_N f_N(0)\ge\mathcal C-\varepsilon$。由[两份相干支路 (3)](channel.md#两份相干支路的一阶式)得
$$
       \limsup_N|\partial f_N|
          \le \varepsilon/t+t[B_v-I_v(X:Y\mid D)]+C t\log(e/t).
$$
另两项仍可按[原 (6)](channel.md#先把给定片补全)取步长
$u_0=(1+\log m_X)^{-1}\sqrt{\varepsilon/\log(e/\varepsilon)}$。
以 $B_*$ 表中括号，取
$t=\sqrt{\varepsilon/[\log(e/\varepsilon)+B_*]}$，用
$\log(1+B_*)\le B_*$，乘回 $\|b\|$ 即得 (2)。变更 $Y$ 时只须在 (3) 与 (4) 中交换 $X,Y$，在补槽误差两项中仍按 $m_X$ 计费。

若改 $Z$，只需比较 $I(X:YZ)$ 与 $I(X:Z)$。对于前者将 $Z$ 还原成整片 $\mathcal B(\mathcal K)\bar\otimes D$。对固定矩阵 $X$，整片与固定输出 $Y$ 一同作为另一端。其普通互信息等于 $2S(X)$ 减 $X$ 同另一端对易子的互信息。实现 $X,Y$ 后，后一端的对易子在 $\mathcal K$ 上恒等，拉回所有输出之前只涉及 $D'$。对 $I(X:Z)$ 也同样以整个 $D$ 端代替。因此两项均有 (4) 的相应版本，原点各距上界至多 $\delta$，$v$ 分支均至多为 $2\log m_X$。在 (3) 的相干支路估计中用步长 $u_0$ 即得 (2)，这里不产生 $B_v$。

## 分支只依赖对易子

以下选一个测量端，记其代数为 $M$。令 $\omega'_v$ 为 $v$ 在 $1\otimes M'$ 上的态，等同于 $M'$ 上的态。由 (3)，$B_v$ 只依赖 $\omega'_v$。下面给三份互相独立的上盖，用于[横截口的条件信息](energy.md#结论)。常数按该文的盘和横截参数读取。

* 若 $\omega'_v$ 由某一物理单位向量 $\zeta$ 给出，则 $B_v\le\delta(\zeta)$。确实对 $\zeta$ 直接在原测量端使用 (3)，再把仍有限的另一个测量端放大到整片即可。若 $\omega'_v$ 由任意物理密度矩阵 $\sigma$ 给出，则对任意 $\eta>0$，
$$
            B_v\le C_\eta w^{-2}
                              \operatorname{Tr}\sigma(1+D_{\rm p})^{6+\eta}.
                                                                    \tag{5}
$$
只须对 $\sigma$ 用谱分解。在 (3) 右端各项上用标号熵上盖混合误差，以[径向能量 (2)](energy.md#高能尾与混合态)估每个本征向量的条件信息及总标号熵。只对右侧有限时使用。故可对一切实现同一对易子态的密度矩阵取下确界，无须给 $v$ 的每个辅助分量估高能。
* 若有 $Q\in M$、$Q\ge0$、$\omega(Q)=1$，使 $\omega'_v(R)=\omega(RQ)$ 对 $R\in M'$ 成立，则
$$
                  B_v\le C w^{-2}
                        \omega\big(Q[1+\log_+^2 Q]\big).             \tag{6}
$$
先取有界的 $Q$。由[收窄横截的估计 (1)](../membrane/pinch.md#结论)在测量端的版本，对 $W\in M$ 有
$$
             \delta(W\Omega)\le C w^{-2} p_W
                               [1+\log(\|W\|^2/p_W)]^2 ,
                         \qquad p_W=\|W\Omega\|^2 .
$$
这里 $\delta$ 保留实际概率。说明测量端版本。按[整只半面并入一端 (2)](wedge.md#将整只半面并给一端)，把 $W$ 放在原先就有的测量端。对[变宽切缝的式 (4)–(6)](../membrane/pinch.md#从横截线向内放宽)，将 $W$ 的原格实现放在 $P$ 内。切口两岸的普通信息中让含 $W$ 的一侧为远端，预读真角后的两项原本都把 $P$ 放在远端，均可用该文 (3)。所剩 $p_W I^e(P:Y_0\mid X)$ 直接由 $I(P:Y_0\mid X)$ 上盖，因为仪器只作用于 $P$。其余取宽度和传递的步骤不变。一般 $W$ 先取紧内收缩强星逼近，所用任意固定有限端条件信息按[固定测量的连续性](../fixed/matrix.md#一边读数的互信息)传递，再取上确界。普通信息的两端若正离有界，直接用[远端的概率对数](../cofinal/event.md#只损失一份概率对数)和普通信息的单向传递即可。对一端为同心整外部的情形，必要时按[保持整环的反演](poisson.md#同一套短弧试验的反演)交换两端。
* 具体证明 (6)，按 $[0,2]$ 及 $(2^k,2^{k+1}]$、$k\ge1$ 分割 $Q$，令 $W_k$ 为 $Q$ 限于相应谱段再开平方，$q_k=\|W_k\Omega\|^2$。由于 $R$ 同 $Q$ 对易，$\omega'_v$ 就是各向量 $W_k\Omega/\sqrt{q_k}$ 在 $M'$ 上的混合，权重 $q_k$，略去零项。按 (3) 右侧先估标号混合，再用上式，有
$$
       B_v\le C w^{-2}
                    \sum_k q_k[1+k^2+\log^2(1/q_k)] .
$$
若 $q_k\ge e^{-2k-2}$，则对数平方至多 $4(k+1)^2$。其余指标用 $q\log^2(1/q)\le C\sqrt q$ 即可求和。于是得到 (6)。同一证明允许 $Q$ 为从属于 $M$ 的正自伴算子，右侧的对易子态按 $Q^{1/2}\Omega$ 解释。当 $b=K\Omega$ 时可取 $Q=K^*K/\|b\|^2$，得到一项至多为 $C w^{-2}[1+\log(\|K\|/\|K\Omega\|)]^2$ 的代价。这比直接用 $2\log m_Y$ 或 $2\log m_X$ 更适用于输出阶数很大的变化。

## 与真实割线的匹配

在[同一平均的割线条件 (5)](poisson.md#接到两份场的条件)中，每份固定的 $\ell$ 均可另加若干上述向量造成的矩阵切向。只须在 $\varepsilon=\varepsilon_{\ell n}\downarrow0$ 时有
$$
     \sqrt\varepsilon\sum_j\|b_{\ell n j}\|
               \sqrt{\log(e/\varepsilon)+B_{v_{\ell n j}}}=o(1)
$$
且每项满足 (1)，即可对同一份仪器忽略这些变化。条件端只计真空向量变化的范数。测量端可按对易子态的能量或 (6) 估计，与局部变化由多少内部词相加无关。这里只证明一组可供匹配的变化，不断言实际两场在无限多级上已达到该匹配。
