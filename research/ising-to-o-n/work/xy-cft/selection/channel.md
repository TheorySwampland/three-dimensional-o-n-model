# 任意一槽的局部仪器变化不贡献极限导数

**研究推导，待复核。** 本页是在一份固定场上关于实际矩阵的估计。设 $A,B,D$ 为三个对易的片代数，
$\mathcal C=I(A:B\mid D)<\infty$，取[三处精度](../cofinal/tower.md#四个小量)的有限输出 $X,Y,Z$。也允许 $D$ 为空、$B$ 是整外部。取 $0<\varepsilon\le1/4$，写 $m_X$ 为 $X$ 的矩阵阶数。假设
$$
 \begin{aligned}
         0&\le\mathcal C-I(X:Y\mid D)\le\varepsilon,\\
         0&\le I(X:D)-I(X:Z)\le\delta,\\
         0&\le I(X:YD)-I(X:YZ)\le\delta,\qquad
                      \delta=\frac{\varepsilon}{1+\log m_X}.
 \end{aligned}                                                       \tag{1}
$$
最后两项只须在已选定 $X,Y$ 后调小条件槽误差，见[固定的线性检测](../cofinal/select.md#选择新的等距列)及[统一有界能精度](../cofinal/uniform.md#选择条件槽)。若 $X$ 的最终输出还经过严格正的加噪报告，可先固定该端的报告规则与输出阶数，再选条件槽的精度。末节也给出只依赖报告前阶数的做法。

## 单槽的变化

任一槽的读数都可写成
$$
                     \Phi(b)=V^*(b\otimes1)V,\qquad V^*V=1 ,
$$
其中有限列 $V$ 的每个矩阵块都在该槽所属片代数中，允许有一个被丢弃的有限辅助槽。取同片同型列 $K$，满足 $K^*V+V^*K=0$。保持另外两槽的实际读数，按
$$
             \dot\Phi(b)=K^*(b\otimes1)V+V^*(b\otimes1)K
$$
产生联合矩阵态的变化 $\dot\rho$。允许把 $V$ 和 $K$ 同时补零。则
$$
       \boxed{\qquad
      |\partial I_\rho(X:Y\mid Z)(\dot\rho)|
                \le C(1+\mathcal C)\|K\|
                       \sqrt{\varepsilon\log(e/\varepsilon)} .
             \qquad}                                                \tag{2}
$$
常数 $C$ 为数值常数，不计仪器的输出阶数或最小本征值。这里导数按真空矩阵对数读取，有核时取支撑上的对数。支持该导数的一条真实路径见下节。三槽的变化可以叠加，右端相加即可。无需在片中共同选一份酉，也允许已经固定的局部词之间互不对易。

## 两份相干支路的一阶式

先给模型无关的有限维估计。设 $u,v$ 为两份单位纯化，$\operatorname{Re}\langle u,v\rangle=0$。读出一组有限槽，$\rho,\sigma$ 为两份输出，$\rho_t$ 是 $(u+t v)/\sqrt{1+t^2}$ 的输出。允许先过同一固定等距再丢弃任意槽，用 $\dot\rho$ 表 $t=0$ 的导数。若 $F$ 为有限个矩阵熵的有号和，系数绝对值和至多四，则对 $0<|t|\le1/2$，
$$
 \boxed{\quad
  (1+t^2)F(\rho_t)
       = F(\rho)+t\,\partial F_\rho(\dot\rho)+t^2 F(\sigma)
                                 +O(t^2\log(e/|t|)).
       \quad}                                                       \tag{3}
$$
余项常数绝对。特别可将 $F$ 换成普通或条件互信息。给出单个矩阵熵的证明，各边缘均相同。

先取平均态 $m=(\rho+t^2\sigma)/(1+t^2)$。两份 $\rho_{\pm t}$ 的熵平均与 $S(m)$ 相差至多
$h_2(t^2/(1+t^2))$，因为隐去正负号的损失不超过在读出**以前**的纯态混合熵，而后者是
$(|u\rangle\langle u|+t^2|v\rangle\langle v|)/(1+t^2)$ 的熵。这里 $h_2$ 为二元熵。将 $S(m)$ 同 $(S(\rho)+t^2 S(\sigma))/(1+t^2)$ 比较也至多付这一数。由此得到 (3) 的偶部。

对奇部用[中点一阶式 (1)](../cofinal/midpoint.md#不需最小本征值的二次余项)。两份纯化距离至多 $2|t|$，故
$$
      \tfrac{1+t^2}2 [S(\rho_t)-S(\rho_{-t})]
                  =-t\operatorname{Tr}\dot\rho\log m + O(t^2).
$$
记 $M=\rho+t^2\sigma$。在 $\rho$ 的支撑上取本征值 $\lambda>0$ 及谱投影 $P_\lambda$，在 $M$ 的支撑上取 $\mu>0$ 及 $Q_\mu$。按概率
$\lambda\operatorname{Tr}(P_\lambda Q_\mu)$，用 $x=\log(\mu/\lambda)$ 得
$$
 \begin{aligned}
       E e^x &\le \operatorname{Tr}M=1+t^2,\qquad
       E e^{-x}=\operatorname{Tr}\rho^2M^{-1}\le1,\\
       \operatorname{Tr}\rho(\log M-\log\rho)^2
                    &=E x^2\le E[e^x+e^{-x}-2]\le t^2 .
 \end{aligned}
$$
第二项用 $M\ge\rho$，故 $\rho^{1/2}M^{-1}\rho^{1/2}\le1$，所有逆只在支撑上取。对数在各自核上补零即可。因为 $\dot\rho$ 是 $|u\rangle\langle v|+|v\rangle\langle u|$ 的读出，其支撑两侧同时压到 $\rho$ 的核上时为零，且 $\operatorname{Tr}\dot\rho=0$。因此
$$
              |\operatorname{Tr}\dot\rho(\log m-\log\rho)|
                      \le2\big[\operatorname{Tr}\rho
                               (\log M-\log\rho)^2\big]^{1/2}
                      \le 2|t| .
$$
得到 (3) 的奇部，特别验证了零点处的实际导数。此处直接从中点换回未变矩阵的对数，未用边缘的最小本征值。

对 (2) 利用齐次性取 $\|K\|\le1$。在被丢弃的辅助位置增加一列槽，令
$$
         V_0=(V,0),\qquad V_1=(K,E(1-K^*K)^{1/2}),\qquad
              V_t=\frac{V_0+tV_1}{\sqrt{1+t^2}},
$$
$E$ 把缺少的那一列放在任一固定输出位置。两部分辅助标号互异。于是 $V_0,V_1,V_t$ 都是同片等距，导数读数正是 $\dot\Phi$。对所有其它槽取共同等距，将它们的矩阵块与这份变化相乘即可实现 (3) 的两份纯化。范数为一、实内积为零均由等距关系和异片对易性得到。

## 先把给定片补全

当变化在 $X$ 或 $Y$ 上时，记变化后的两端为 $X_t,Y_t$，其中只有一端变动。先在 $Z$ 后继续追加有限槽 $Z'_N$，写 $J_N=ZZ'_N$。可以选一列使
$$
        I(X_t:J_N)\to I(X_t:D),\qquad
        I(X_t:Y_t J_N)\to I(X_t:Y_tD)
$$
对原读数、$V_1$ 读数及下文要用的有限多个 $t$ 同时成立。确实把已有的 $Z$ 读数作[保持原输出的扩大](../cofinal/tower.md#一组保持原输出的扩大)，原来被弃的辅助槽仍可先留着，新增槽允许将它一并读出。这样能经后处理逼近条件端的任意有限表，故上式来自[一边的有限输出](../fixed/matrix.md#一边读数的互信息)。若旧读数采用私有随机化，也可先用同片等距实现它，保留全部新槽后再丢掉旧读数中本来要丢的辅助槽，$Z$ 为指定的旧边缘。以下可直接把这些辅助槽放在 $Z'_N$ 内。

令
$$
 \begin{aligned}
   f_N(t)&=I(X_t:Y_t\mid J_N),\\
   a_N(t)&=I(X_t:Z'_N\mid Z),\\
   b_N(t)&=I(X_t:Z'_N\mid Y_t Z).
 \end{aligned}
$$
于是
$$
                  I(X_t:Y_t\mid Z)=f_N(t)+a_N(t)-b_N(t).
                                                                    \tag{4}
$$
取 $\partial$ 表 $t=0$ 一阶导数，另用下标 $[1]$ 表由 $V_1$ 产生的读数。由 (3)，对任一 $0<t\le1/2$，
$$
 \begin{aligned}
  t|\partial f_N|
     &\le(1+t^2)\max_\pm f_N(\pm t)
                - f_N(0) -t^2 f_{N,[1]}+C t^2\log(e/t).
 \end{aligned}
$$
右端中的 $f_{N,[1]}\ge0$，两符号的首项在 $N\to\infty$ 时至多变成 $(1+t^2)\mathcal C$，原点值则至少趋到 $\mathcal C-\varepsilon$。因此
$$
       \limsup_N|\partial f_N|
               \le\varepsilon/t+t\mathcal C+C t\log(e/t) .          \tag{5}
$$
对 $a_N,b_N$ 按 (1) 均有原点值在 $[0,\delta]$。例如 $b_N(0)=I(X:YJ_N)-I(X:YZ)$，而 $YJ_N$ 仍只是 $YD$ 的输出。又它们所有分支的值非负且不超过 $2\log m_X$。取相反的符号用 (3)，对任一 $0<u\le1/2$ 都有
$$
        |\partial a_N|+|\partial b_N|
             \le 2\delta/u+4u\log m_X+C u\log(e/u).                 \tag{6}
$$
故由 (4)–(6)，取
$$
             t=\frac{\sqrt\varepsilon}{\sqrt{\log(e/\varepsilon)}},
              \qquad u=\frac{t}{1+\log m_X},
$$
再送 $N\to\infty$ 即得 (2)。这里 $u\log(e/u)\le t\log(e/t)$。需要在两类费用中选不同步长，以免将第一项的损失也乘上 $\log m_X$。

## 只变更给定槽

此时 $Z_t$ 沿前述等距路径，$X,Y$ 不动。写
$$
                I(X:Y\mid Z_t)=I(X:YZ_t)-I(X:Z_t).
$$
右侧两项分别以 $I(X:YD)$ 和 $I(X:D)$ 为上界，原点值距各自上界至多 $\delta$。上界本身不超过 $2\log m_X$，故按 (5) 的证明而以 $u$ 作步长，两项的导数分别至多
$$
                     \delta/u+2u\log m_X+C u\log(e/u).
$$
得 (2)。若 $D$ 为空，则 (5) 直接对普通信息使用即可。

若 $X$ 最终还作一次固定私有报告，且只允许在这一步以前变更 $X$，则 $m_X$ 可取报告前的矩阵阶数。确实 (6) 及本节给定槽的估计中，所有涉及 $m_X$ 的上界只用 $I(X:W)\le2\log m_X$，$W$ 是其它槽的任意合并。对报告后的各分支用数据处理即可。若允许任意变动报告本身，则按 (1) 原样使用报告后的阶数。

## 真实割线的一个充分条件

在[共同实时间平均 (5)](poisson.md#接到两份场的条件)中令第 $\ell,n$ 项按 (1) 取精度 $\varepsilon_{\ell n}\downarrow0$，只需对每一固定 $\ell$ 送 $n\to\infty$。将待证的真实矩阵切向同该处一次输入造成的矩阵切向相减。若对每个固定 $\ell$，差可以写成

* 不同槽的上述同片等距变化之和，满足
$$
       \sum_j\|K_{\ell n j}\|
               =o\!\left([\varepsilon_{\ell n}
                           \log(e/\varepsilon_{\ell n})]^{-1/2}\right),
$$
* 及一项 $E_{\ell n}$，满足
$$
             \|E_{\ell n}\|_1(1+|\log\lambda_{\ell n}|)=o(1)
$$
其中 $\lambda_{\ell n}$ 取[固定线性矩阵 (4)](../cofinal/select.md#严格正的线性矩阵)的真空下界，

则该处 (5) 成立。确实首项用 (2)，余量直接用四份矩阵对数。也可直接要求余量同四份有号对数的配对趋零。这些同片变化可依赖整个检测级，不必在不同 $n$ 或几何之间来自同一导子。这里仍保留[真实割线本身可按级求和的条件](poisson.md#接到两份场的条件)，没有从单槽结论推出两场间局部词的变分一定有这一分解。
