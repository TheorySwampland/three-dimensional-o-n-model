# 即使给出一面全部少一轴，再沿这一轴自适应读取

**研究推导，待复核。** 取[削弱报告分部](ball.md#在实际柱上)的实际柱，$\ell=L$ 时右侧预测 $Q_\tau$，$\ell=R$ 时左侧预测。这里取出的概率是相对于一份普通高斯切口的改权。允许任一预选的共同遗漏轴，还可在看完它的正交补后按记录选点、选线性组合逐次补读。结论只关于固定中心有异常所需的检测能力。

## 逐个标出的切口

先在所用时间集内均匀取 $\tau$，在截面上均匀取 $b$，再按实际柱取一份切口报告 $O=\Xi_\tau$。合称普通概率 $P$，后文不再把时间、截面求和。写
$$
               B=B^\ell_{\tau,b},\qquad
                     g=\partial_{O_b^Y}Q_\tau .
$$
于是[球内分部与预测耗散](ball.md#在实际柱上)给
$$
     P B\le C n^{-2\theta}\log^{2\theta}(2n),\qquad
     P g^2\le C/n^2,\qquad
     P(B g)\ge c/(n\log(2n)).
                                                                    \tag{1}
$$
同时 $|g|\le C n^2$ 逐点成立。由[桥的协方差梯度 (3)](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)，转移中的时间离整层至少 $1/4$，所预测读数模长至多 $C(n^2+w n^3)\le C'n^2$。可将 $g$ 换成 $|g|$ 或正部。

给定 $\tau,b$ 后取与 $T$ 夹角余弦至少 $c_*>0$ 的一根确定单位轴 $a$。给定整份 $O^\perp=\Pi_{a^\perp}O$，允许依次取只用这份资料、以往答案及独立随机数选择的实单位向量 $v_j$，读取
$$
                  v_j\cdot O^a,\qquad O^a=(a\cdot O_b)_b .
$$
每步 $v_j$ 与此前各向量正交。可以自适应停止，以下只需逐次平方费用上限
$$
                      \sum_j\|v_j\|_1^2\le A .
$$
写 $\mathcal D$ 为最后读到的全部信息，含 $\tau,b$ 和独立随机数。则
$$
 \boxed{\qquad
             P\big[(P[B\mid\mathcal D])^2\big]\le C e^{C A} P B .
        \qquad}                                                      \tag{2}
$$
常数依赖 $c_*,\beta$。也可每步读 $v_j\cdot O^a$ 加额外独立噪声，再保留下来，仍要求所用方向彼此正交。此时允许先无噪声读出再加噪声。取 $v_j$ 为坐标即是任选不同位置。

事实上，先固定 $\tau,b,O^\perp$。令 $m=P[B\mid\tau,b,O^\perp]$，由[删掉一轴 (5)](ball.md#线性报告)有 $m\le c_*^{-1}$。$m=0$ 的情形直接跳过。把普通律和 $B/m$ 倾斜的条件律分别称为第一律和第二律。两律下 $O^a$ 均为有界信号加独立高斯，每点信号绝对值不超过一，方差 $\sigma^2=u(1-u)/\beta\ge c_\beta$。第二律使用[非负混合 (1)](ball.md#球内的正测度)，其信号也在同一个立方体内。这里倾斜常数只在给出 $O^\perp$ 后出现。

给定以往记录，在每份律下新答案都是方差 $\sigma^2$ 的一维高斯混合，均值位于 $[-\|v_j\|_1,\|v_j\|_1]$。这是按给定信号和已读方向对正交补的高斯作条件化。即使以后方向依赖过去，逐个答案仍有此表示。两份一维高斯的密度比在分母律中的二阶矩为 $\exp((m_2-m_1)^2/\sigma^2)$，由 $p^2/q$ 共同凸性，两混合的同一矩至多 $\exp(C\|v_j\|_1^2)$。所以累积似然的平方乘 $\exp(-C\sum_{k\le j}\|v_k\|_1^2)$ 是第一律下的非负超鞅。停止时乘回 $m^2\le c_*^{-1}m$，再取平均得到 (2)。

## 大信号对任一删轴的条件熵

固定 $0<\eta<2\theta$，取 $A\le c_\eta\log n$，常数 $c_\eta$ 充分小。写 $H=B g_+$，由 (1) 有 $P H\ge c/(n\log(2n))$。则改权
$$
                            dR=\frac{H}{P H}\,dP
$$
在每种允许的读取方案上都满足
$$
 \boxed{\quad
      R\!\left\{\frac{B}{P[B\mid\mathcal D]}>n^\eta\right\}
           \longrightarrow1,\qquad
      E_{R_\mathcal D}D(R(\cdot\mid\mathcal D)\Vert
                           P(\cdot\mid\mathcal D))
                      \ge (\eta-o(1))\log n .
       \quad}                                                        \tag{3}
$$
分母为零时把商记为零。事实上，在补事件上 $B^2\le n^\eta B\,P[B\mid\mathcal D]$。先在这里用 Cauchy，再用 $P(B\,P[B\mid\mathcal D])=P[(P[B\mid\mathcal D])^2]$，可见删去该事件只留下 $R$ 质量至多
$$
        \frac{n^{\eta/2}
                      \sqrt{P[(P[B\mid\mathcal D])^2]\,P g^2}}{P H}
        \le C n^{\eta/2-\theta}e^{C A}\log^{1+\theta}(2n)=o(1).
$$
而在每份普通条件律中该事件概率至多 $n^{-\eta}$。取条件二元相对熵并平均即得末式。这里第一式的事件依赖读取规则，$R$ 本身不依赖它。

同样，由 (1)、(2)，对任何非负 $\mathcal D$ 可测的 $\widehat g$ 满足 $P\widehat g^2\le C n^{-2+\epsilon}$、$\epsilon>0$ 充分小，
$$
                P(B\widehat g)=o(P H).
$$
因此若有 $g_+\le \widehat g$ 逐点成立或 $P[B(g_+-\widehat g)_+]=o(1/(n\log n))$，就可排除这张图。只在普通 $P$ 下有好的二阶逼近还不够。

## 允许一个方向上的上闭包

还有不受额外读取次数约束的一种上盖。若 $G$ 非负，固定 $\tau,b,O^\perp$ 后对报告的所有 $a$ 坐标都不减，则对任意确定 $K>0$ 都有
$$
               \boxed{\qquad
                    P(B G)\le K\,P B+\frac{P G^2}{c_* K}.
                    \qquad}                                         \tag{4}
$$
把 $G$ 截到 $K$ 后直接取质量，对 $(G-K)_+$ 用[有方向的支配 (3)](ball.md#球内的正测度)和 $(G-K)_+\le G^2/K$。送到平衡点便得 $P(B G)\le C\sqrt{(P B)(P G^2)}$。因此前一节的 $\widehat g$ 也可取任一这样的非减上盖，不要求本身由删轴资料算出，尤其可取 $\sup\{g_+(O^\perp,z):z\le O^a\}$。上界 (4) 并未把对高维下半空间取上确界的代价控制住。
