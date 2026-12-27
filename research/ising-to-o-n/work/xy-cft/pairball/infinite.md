# 无穷正底矩时的径向入口路径

**研究推导，待复核。** 在[最外层单位的极小系](../fixed/station.md#结论)上，取真壁端值为零的分支。令 $\theta$ 为样本，$\vartheta$ 为单位乘二。物理角空间是三次底荷 $\beta$ 的 $\mathcal K_\beta=L^2(q)$，正单位底态为 $v$，$\mu=v^2q$。采用[无穷占据的调和投影](../fixed/profile.md#可能的损失仅由调和部分造成)
$$
        Y_\theta=W\int_{(0,1]}r^{-1}\,d\lambda_{\theta,x}(r),
                    \qquad h_\theta=\lim_{t\to\infty}S_tY_\theta .
$$
$S_t=e^{-tH}$，$h_\theta$ 非负、热调和、水平平移不变，且 $h_{\vartheta\theta}=L_2^* h_\theta$。$C_1=e^{-C}$ 为反演后的热步。以下不用 $\int vh_\theta\,dq<\infty$。

## 一份有限的正测试

定义 $\xi_\theta=C_1 h_\theta,\ F_\theta=\xi_\theta/v$。两者在角上几乎处处有限。确实按[极小系的固定壁坐标 (6)](../fixed/station.md#固定壁径向坐标的连续性)，给几何常数 $B$ 取足够大的二幂，再取内壁半径 $s=1/(2B)$。可取连续非负测试 $0\le\varphi\le1$，支在 $[0,K]$，使
$$
       Z_\theta=s^{-3}F_s^{\rm wall}\varphi(t/G_s^{\rm wall}),
          \qquad  b_\theta=2^{-3}x_{1/2}(Z_\theta),\qquad
            0\le b_\theta\le v,\quad\langle v,b_\theta\rangle\ge1/2 .
$$
这里 $t$ 为真面振幅单位。两个上标表示[两份真壁预测](reverse.md)，以免同 $F_\theta$ 混淆。所列次序不等式由[球壳正锥 (2)](shell.md#结论)。可以使 $B/2$ 也满足同一几何要求，于是 $b_\theta$ 是前一个径向坐标的正热像乘常数，故在本荷严格正，见[正热步填满支撑](../fixed/fusion.md#正热步填满支撑)。

按[局部原格读数的整面向量 (2)](radial.md#结论)，$Z_\theta$ 在距离 $1/2$ 的面预测为 $8 C_1 b_\theta$。依[真面一阶上界 (2)](../fixed/profile.md#将远壁测试留在源侧)，
$$
              8\langle b_\theta,C_1Y_\theta\rangle
                 \le\lim t E Z_\theta
                 \le s^{-3} K .
$$
因此 $C_1Y_\theta$ 及 $\xi_\theta$ 都有限几乎处处。进一步的[低阶矩](../fixed/power.md)给
$$
                \sup_\theta\int F_\theta^p\,d\mu<\infty
                             \qquad(0<p<1).                         \tag{1}
$$

## 可数分片的整线入口

每只球心任意、半径 $l=2^{-j}$ 的严格内球都有
$$
               J_{z,l}^* \xi_\theta=\xi_{\vartheta^{-j}\theta}.
$$
这是对[子球有限运动 (3)](affine.md#平移的有限公式)取伴随。只用 $S_u h_\theta=h_\theta$、水平平移不变及伸缩换元，不用 $\langle v,h_\theta\rangle$ 的大小。

置 $P_s f=e^{3s}v^{-1}e^{-sD}(vf)$ 和
$$
           f_j=2^{-3j}F_{\vartheta^j\theta},\qquad j\in\mathbb Z .
$$
则 $P_{\log 2} f_{j+1}=f_j$。有一份路径测度 $\mathbb Q_\theta$，第 $j$ 处的 $X_j$ 服从 $f_j d\mu$，每次向前一个较小指标的转移为 $P_{\log2}$。分片取 $X_0$ 上 $f_0\le K$ 得到有限测度，按正整数 $K$ 穷尽。具体地，对固定整段 $m\le j\le n$，相对同一核的平稳概率 $\mathbb Q_0$ 使用密度
$$
                     f_n(X_n).
$$
两端均相容。令 $m\le0\le n$，按上述有穷片再用可数表延拓即可。即使 $f_0$ 不可积，$f_j(X_j)$ 在实际路径上对每个整数 $j$ 仍有限且严格正。对 $h_\theta\ne0$，有穷片中也确有正质量，因 $C_1$ 的正性及单射性。

则
$$
 \boxed{\qquad
     \lim_{j\to+\infty}\frac{\log f_j(X_j)}j=+\infty,\qquad
     \lim_{j\to-\infty}\frac{\log f_j(X_j)}{|j|}
                       =3\log2
                         \quad\mathbb Q_\theta\text{ 几乎处处}.
     \qquad}                                                       \tag{2}
$$
第二式将使用额外的驻定条件，在下段单列。此处指数的正号来自使用真正的入口密度，包含 $2^{-3j}$。

## 向上的增长和向下的驻定性

先证第一式，给定样本即成立。由 (1)，固定 $0<p<1$ 和 $K>1$，有
$$
    \mathbb Q_\theta(f_j(X_j)\le K)
                  \le K^{1-p}\int f_j^p\,d\mu\le C_p K^{1-p} 2^{-3pj}.
$$
此处每项已按可数分片的测度读取。向 $+\infty$ 求和，知每个固定高阈值最终都一直被超过。

由 $P_{\log2}$ 在二阶紧，固定任意 $R>0$，原平稳链在一份 $\mu$ 测度趋零的集合 $E_j$ 上的
$\|\mathbf1_{E_j}P_{\log2}\|_{2\to2}$ 最终小于 $e^{-2R}$。取 $E_j=\{f_j>1\}$，其小量由 (1) 给出。对任一充分大的固定 $m$，在 $m\le j\le n$ 同时命中各 $E_j$ 且 $f_n(X_n)\le e^{Rn}$ 的 $\mathbb Q_\theta$ 质量至多
$$
                   e^{Rn}e^{-2R(n-m)} .
$$
确实在第 $n$ 步按上端密度换回平稳概率，然后用[连续乘子估计 (4)](growth.md#紧性压低连续命中的概率)。先对 $n$ 求和再按 $m$ 作并，最后令 $R$ 取全体正整数即得 (2) 第一式。该论证不要求整条链为概率。

第二式对[单位加倍的任一驻定概率](../fixed/station.md#驻定律上的矩)几乎处处的 $\theta$ 成立。可限于 $h_\theta\ne0$ 的不变部分。此时 $\xi_\theta>0$ 几乎处处。事实上 $\xi_{\theta}$ 是 $\xi_{\vartheta\theta}$ 经严格径向热步所得，且后者非零，可先在输入上取一份非零二阶截幅再用单荷严格正性。以下函数可测性由所引文中 $h_\theta\wedge n v$ 的可测性、正热步和单调极限得到。若用共同的角版本，可利用二阶可分性先在乘积概率中取代表，再在可数个移位上一起去掉零集。

按样本概率和 $\mathbb Q_0$ 的乘积，$F_{\vartheta^j\theta}(X_j)$ 形成双向驻定列。由 (1) 知其对数的正部除以 $|j|$ 在 $j\to-\infty$ 时几乎处处趋零。对任意 $\epsilon>0$，坏指标
$$
             F_{\vartheta^{-n}\theta}(X_{-n})<e^{-\epsilon n}
$$
在 $n\ge1$ 中的自然密度为零。确实先对低于一固定阈值的指标用逐点遍历定理，再让阈值沿可数列降到零，条件期望由严格正性降到零。不要求对数负部有一阶矩。

可把密度一的极限补成全列极限。在平稳链给定 $X_{-n}$ 后，向上读的非负过程
$$
                    \frac{f_j(X_j)}{f_{-n}(X_{-n})},
                              \qquad -n\le j\le0
$$
为均值一的鞅。确实 $P_{\log2}$ 可逆向取作平稳转移，且 $P_{\log2}f_{j+1}=f_j$，条件化后分母已固定且有限正。故以 $e^{\epsilon n}$ 作最大值阈值，失败概率至多 $e^{-\epsilon n}$。沿 $n$ 求和，几乎处处最终总可用这份上界。

若 $F_{\vartheta^{-n}\theta}(X_{-n})<e^{-3\epsilon n}$ 仍有无穷多个 $n$，取
$0<\delta<\min(1/2,\epsilon/(3\log2))$。对每个足够大的此类 $n$ 和 $n-\delta n\le m\le n$，必有
$$
         F_{\vartheta^{-m}\theta}(X_{-m})
              \le 2^{3(n-m)}e^{\epsilon n}e^{-3\epsilon n}
              < e^{-\epsilon m}.
$$
这与坏指标密度为零矛盾。令 $\epsilon$ 沿正有理数趋零，得 $j\to-\infty$ 时 (2) 第二式先在平稳链成立。对每个典型样本，$\mathbb Q_\theta$ 在直到零的事件上相对于 $\mathbb Q_0$ 只乘 $f_0(X_0)$，故结论传给实际链。

这样，(2) 两端分别有超指数和固定指数的增长。即使正底矩无穷大，也能在路径上比较它们。以下给出其中一项解码结论。

## 有限片上的过早返回

固定样本及一份 $0\le g\le1$，$m=\int f_0 g\,d\mu\in(0,\infty)$。可以取 $b_\theta/v$，或取有限截幅事件。用 $g(X_0)/m$ 乘 $\mathbb Q_\theta$ 得到概率 $\mathbb P_g$。在 $X_n$ 上的密度为
$$
              f_n P^n g/m,\qquad P=P_{\log2},\qquad n\ge0 .
$$
给定这一次记录后，另走一条使用原核 $P$ 的链，初值为 $X_n$，第 $j$ 步记为 $\widehat X_j$。原来向下的真实条件核因乘了 $g$，不必等于这次重走的核。

令 $E_l$ 为指标 $l$ 所用的角事件，只要求
$$
                        \int_{E_l}F_{\vartheta^l\theta}\,d\mu\le K .
$$
例如可取 $F_{\vartheta^l\theta}\le K$。则对 $1\le k\le n$，
$$
       \boxed{\quad
          \Pr_g\{\exists j\le n-k:\widehat X_j\in E_{n-j}\}
                     \le\frac{8K}{7m}8^{-k}.
                  \quad}                                           \tag{3}
$$
确实先去掉初始密度中的 $P^n g\le1$，向下走 $j$ 步即只剩 $f_{n-j}/m$。用 $E_{n-j}$ 的假设，再加和几何级数即可。该式也在真实路径上成立，直接去掉 $g$ 即可。若只想读 $n$ 的估计量、不能预先使用 $n$ 来选 $E_l$，可给全部指标取相同的 $E$，但须另有上述共同积分界。对含样本的链也可把当前样本 $\vartheta^n\theta$ 当作已知记录，按 $\vartheta^{-j}$ 一起重走。

## 一次初始测试在远端还留下多少

令 $\mathcal T_n=\sigma(X_j:j\ge n)$。在 $\mathbb Q_\theta$ 的二阶空间中，$g(X_0)$ 的 $\mathcal T_n$ 正交投影恰为
$$
            Z_n=P^n g(X_n),\qquad
              \|Z_n\|_2^2=\int f_n(P^n g)^2\,d\mu .
$$
对有穷片先按逆向核核对即可，或直接对 $\mathcal T_n$ 的非负简单测试换序。每份 $Z_n$ 非负、至多一，且 $\int Z_n\,d\mathbb Q_\theta=m$。令
$$
                 d(g)=\lim_{n\to\infty}\int f_n(P^n g)^2\,d\mu .
$$
极限存在，因递减子空间的投影在二阶收敛。以下三项等价。

* $d(g)>0$。
* 在 $\mathbb P_g$ 下给定 $X_n$ 后用无权核重走 $n$ 步，终点再以 $g$ 为成功概率作试验，其无条件成功概率有严格正的下界，对所有 $n$ 成立。
* 在向大尺度无穷远的尾事件域中，有一只 $\mathbb Q_\theta$ 质量有限且 $\mathbb P_g$ 概率严格正的事件。

第二项的概率恰为 $\|Z_n\|_2^2/m$。对第三项，令 $Z_\infty$ 为递减投影的极限。按可数多个事件域的完备化读，它对尾事件域可测，也可用二阶收敛子列的上极限作同一版本。它在 $[0,1]$ 内，一阶积分至多 $m$。若 $d(g)>0$，取一份 $Z_\infty$ 严格正的超水平集 $E$，质量有限且 $\int_E g(X_0)=\int_E Z_\infty>0$。反向由同一个投影等式即得。

若 $d(g)>0$，取上述 $E$ 后归一其限制，得到一条真正的概率入口，保留相同的反向核 $P$，每个尺度的密度至多为 $f_j/\mathbb Q_\theta(E)$。由 (1) 在 $j\to\infty$ 时与 $\mu$ 的重叠趋零。故可对这份限制使用[高阈首次进入](decoder.md#以首次进入估计)的离散版，无需连续时间平均。这里只保留同心径向核。若还要保留全体球心的仿射子球式，尚须另证对相应尾事件的相容性。

若 $d(g)=0$，则
$$
            E_{\mathbb P_g} P^n g(X_n)\longrightarrow0,\qquad
            E_{\mathbb P_g}\log\frac1{P^n g(X_n)}
                                                \longrightarrow\infty .
$$
第二式可由 Jensen 得到。因此在无穷质量的路径上，先局限到一份有限片再从高处重新抽取全部较小尺度，末端有可能失去原来选定的初始测试。(3) 的无条件过早估计尚不足以控制这种重抽后过迟的概率。
