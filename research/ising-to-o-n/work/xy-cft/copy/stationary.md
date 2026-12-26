# 单向能量收缩的平稳极限

**条件定理，研究推导待复核。** 取[半条横轴上的恢复代价](loss.md)的 W 和二进压强前缀均值条件，沿用该页记号。设 $Z_t$ 为一参数强连续酉群，保持真空和右楔代数，且与所有 $U_f$ 交换。假设
$$
      H[Z_{-t}\xi]\le H[\xi]\qquad(t\ge0,
                                    \xi\in\operatorname{Dom}\sqrt H).
                                                                    \tag{1}
$$
以下结论要求磁空间非平凡。只使用这个符号的收缩。

## 非真空不变向量

记 $\mathcal F=\{\xi\mid Z_t\xi=\xi\ (\forall t)\}$，$\mathcal K=\mathcal F\ominus\mathbb C\Omega$。则
$$
                      \boxed{\quad\mathcal K\ne0.\quad}              \tag{2}
$$
更精确地，有一份量化的非真空固定投影下界，见 (6)。它作用于两整楔的关联。若已知某个独立的因子在 $Z_t$ 下没有非真空固定向量，同样可以只在该因子上应用，精确条件见末节。

在磁网中取[一次项的极限群](../modulus/criterion.md#同一个楔自同构群)时，(1) 的一个充分条件是[算子核心](../modulus/sum.md#附加的算子条件)及 $F[w]\ge0$，其中 $F[w]=2\Im\langle Cw,bw\rangle$ 对 $w\in\operatorname{Dom}C$。确实对有界谱带的 $b_n=P_n b P_n$ 取 $e^{it b_n}$，沿用[先截断再搬运](../weakform/operator.md#先截断再搬运)，则 $C$ 不增。先在 $P_n$ 上作用再送 $n\to\infty$，得到 $C[Z_{-t}w]\le C[w]$。按[低阶项和光向复制](../weakform/energy.md#低阶项)取主系数一即给 (1)，该证明只须所用方向的 $C$ 上界。由[反向曲率与一次交换子的等价](../weakform/return.md#等价条件)，$F\ge0$ 等价于反向曲率 $\mathcal R\le H$。还不知道 W 给出这种符号或核心。所得 (2) 也仍容许角向群在另一部分非平凡。

## 另一光向的极限平移

置 $H_t=Z_t H Z_{-t}$。由 (1)，$H_t$ 的形式随 $t\ge0$ 递减。因此 $R_t=(1+H_t)^{-1}$ 递增，强收敛于 $R_\infty$，且 $1\ge R_\infty\ge R_0>0$，最后一个严格号指零核。第一步由预解式的二次变分式，第二步可用正收缩差的平方由该差本身上盖。令 $H_\infty=R_\infty^{-1}-1$。这是非负自伴算子，与 $Z_s,p$ 强交换，因 $Z_s R_t Z_{-s}=R_{s+t}$，且每份 $H_t$ 与 $p$ 强交换。对每个 $a>0$，
$$
         Z_t D_a Z_{-t}\longrightarrow D_a^\infty
                        =e^{ia(p-H_\infty)}\quad\text{强星收敛}.     \tag{3}
$$
在 $R_\infty$ 的谱离开零处用连续函数演算，在零附近用零核撤去截断即可。$D_a^\infty$ 保持真空，并将 $\mathcal M'$ 共轭到自身的子代数，由极限前的包含和强星收敛得到。用 $D_a^\infty$ 代替 $D_a$ 定义 $\pi_g^\infty,\omega_g^\infty$。

## 沿群平均同一个乘积

在两个因子上同时作 $\beta_t=\operatorname{Ad}Z_{-t}\otimes\operatorname{Ad}Z_{-t}$。记 $P$ 为 $\mathcal F$ 的正交投影。取任一自伴张量多项式 $T$。对每个固定 $g$ 有
$$
 \begin{aligned}
       \pi_g(\beta_t T)\Omega&=
          Z_{-t}\pi_g^\infty(T)\Omega+o(1),\\
       \frac1r\int_0^r\pi_g(\beta_t T)\Omega\,dt
                      &\longrightarrow P\pi_g^\infty(T)\Omega
                               \qquad(r\to\infty).                 \tag{4}
 \end{aligned}
$$
第一式用 (3)，因为左槽的位移与 $Z_t$ 交换。第二式是谱定理的均值收敛。对 $T$ 的两个槽做同一份平均十分重要。

设 $c=\omega_g^\infty(T)$，$c_s=\omega_{g+sf}^\infty(T)$，$K=\sum_i\|X_i\|\|Y_i\|$，其中 $T=\sum_i X_i\otimes Y_i$。若存在 $h>0$ 满足
$$
                      c\ge 3h,\qquad c_s\le h\quad(s\ge1),           \tag{5}
$$
则有
$$
 \boxed{\quad
  \int_1^\infty
        \big\|(P-|\Omega\rangle\langle\Omega|)
                  \pi_{g+sf}^\infty(T)\Omega\big\|^2\,\frac{ds}{s^2}
    \ge h^2\exp\big(-(C l/a+\log 2)K/h\big).
       \quad}                                                       \tag{6}
$$
这里 $f,l,g$ 按[恢复代价 (1)](loss.md#两整楔的读数)选择。

事实上令 $T_r$ 为 (4) 中的算子平均，记号表示先在每个 $\pi$ 中作强积分。统一范数上界为 $K$。取连续函数 $0\le\chi\le1$，在 $x\le 2h$ 为零，在 $x\ge 5h/2$ 为一。对效果 $\chi(T_r)$ 用[恢复代价](loss.md#两整楔的读数)，可先用同一份有限 Riemann 和逼近，在每个表示中强收敛，再用支配收敛及下半连续。因 $x\le5h/2+K\chi(x)$ 于 $[-K,K]$，直接得未恢复的概率下极限至少 $h/(2K)$。把过渡终点由 $5h/2$ 改为 $2h+\epsilon$，则下界改为 $(h-\epsilon)/K$。

另一方面，对每个 $s\ge1$，$\chi(x)\le (x-c_s)^2/h^2$。所以由 (4) 及支配收敛，恢复后的概率上极限至多为 (6) 左边除 $h^2$。代入 $D_{\rm bin}(p\Vert q)\ge p\log(1/q)-\log 2$，最后令 $\epsilon\downarrow0$ 得 (6)。这里没有把固定向量的投影误作概率中的纯真空项。

## 选择一份有响应的试验

右楔及反楔对真空都循环。故可取中心化 $X\in\mathcal M,\ Y\in\mathcal M'$ 使 $\Re\langle X^*\Omega,Y\Omega\rangle>0$，即分别逼近同一个非零真空正交向量。取 $T=(X\otimes Y+X^*\otimes Y^*)/2$。由 $D_a^\infty$ 在 $a=0$ 的强连续性，可先固定 $a,h>0$ 使 $\omega_0^\infty(T)>4h$。因 $p$ 在非真空部分的谱绝对连续，取充分大的常数剖面 $b>0$ 后有
$$
                  \sup_{s\ge1}|\omega_{s b}^\infty(T)|<h/3 .
$$
这里用 $\omega_{sb}^\infty(X\otimes Y)=\langle e^{-isb p}X^*\Omega,D_a^\infty Y\Omega\rangle$ 和 Riemann–Lebesgue 引理。

为了得紧支 $f$ 且估计对无上界的 $s$ 一致，使用模推进。取连续 $0\le f_n\le b$，在 $[-n,n]$ 等于 $b$，在 $[-2n,2n]$ 外为零。则 $P_{f_n}\to bp$ 逐谱点。固定 $\eta,\xi$，有
$$
        \lim_{n\to\infty}\sup_{s\in\mathbb R}
            |\langle \eta,(U_{s f_n}-U_{s b})\xi\rangle|=0 .        \tag{7}
$$
在 $p>0$ 的共同谱表示中，$P_{f_n}=p\,c_n$，$c_n$ 与模推进及 $p$ 强交换，因两个动量的模缩放律相同。故在[模推进的直积分坐标](../modular/fiber.md)中可将 $c_n$ 同时对角化为其余标签的有界函数，几乎处处 $c_n\to b$。对固定标签，$\overline\eta\xi$ 是 $dp/p$ 上的可积密度。它的 Fourier 变换在无穷远消失并连续，故自变量从 $s b$ 换成 $s c_n$ 的误差对 $s$ 一致趋零。按标签支配收敛即得 (7)。真空分量没有差。

取固定足够大的 $n$，再将 $f=f_n$ 的平移间距 $l$ 取得足够大。此时 $g$ 有界且在远负半轴以外为零，$U_g\to1$ 强收敛。对所有 $s$，在向量 $X^*\Omega$ 上 $U_{g+sf}-U_{sf}$ 的误差范数相同。于是可保证 (5)，故 (6) 给 (2)。

## 可只排除一个因子

若另有一个闭子空间 $\mathcal L$，包含真空且在 $Z_t$ 下约化，已知其真空正交部分没有固定向量，只须上节取到的 $X,Y$ 还使 $\pi^\infty_{g+sf}(T)\Omega\in\mathcal L$ 对所有 $s\ge1$ 成立，就与 (6) 矛盾。例如有一份非平凡的独立张量因子，含有这对有响应的 $X,Y$，且所有 $U_f,D_a^\infty,Z_t$ 保持此因子作用真空的空间，则该空间必有非真空固定向量。此论证不排除非固定部分的乘积落回非真空固定空间的情形。
