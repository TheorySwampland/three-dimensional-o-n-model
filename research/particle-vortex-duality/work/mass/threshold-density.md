# 三倍矢量质量附近的四次谱密度

**研究推导，待复核。** 保留[三线分离](triple.md)和[三线系数](cut.md)的参数次序，$\mu=\sqrt{8\kappa}>2$ 固定，$d$ 充分小。对任一配平连续聚点，以 $M$ 记质量，取动能归一真磁通 $Y=J/(e/(2\pi))$ 的单次谱 $\rho_e$，即
$$
             \Sigma_Y(p)=(|p|^2 I-pp^\mathsf T)
                                \int\frac{d\rho_e(M)}{|p|^2+M^2}.
$$

## 结论

存在固定 $\eta>0$，可取 $\eta<\mu-2$，对每个紧支在 $(3-\eta,3+\eta)$ 的连续测试 $f$，
$$
          \boxed{\qquad
               \lim_{e\downarrow0}\frac1{e^4}\int f(M)\,d\rho_e(M)
                    =\int_3^{3+\eta} f(M)\,\beta(M)\,dM .
                 \qquad}                                         \tag{1}
$$
极限对各相应聚点一致。$\beta$ 在 $(3,3+\eta)$ 严格正，且
$$
         \boxed{\qquad
           \beta(3+h)=\frac{h}{32\pi^2(\mu^2-4)^2}
                                     +O_\kappa(h^2)
                                \qquad(h\downarrow0).
                \qquad}                                           \tag{2}
$$
更精确地，按[三条线的能量与极化和 (1)](cut.md#结论)，$\beta(M)dM$ 在此为下列测度经 $M=\Lambda$ 的推前，
$$
               \frac{2\Lambda\, S(q_1,q_2)}
                    {3(\Lambda^2-1)^2 E_1 E_2 E_3}
                                \frac{d^2q_1\,d^2q_2}{(2\pi)^4}.
                                                                    \tag{3}
$$
这里 $q_3=-q_1-q_2$，只取 $|q_i|<r$。可令 $\eta$ 小到 $\Lambda<3+\eta$ 自动满足这一限制。单位磁通 $J$ 读此谱还需乘 $e^2/(4\pi^2)$。

特别，刚过三的每个固定开子区间有 $\Theta(e^4)$ 的 $Y$ 谱权。这加强了[近三下界](third.md#结论)，补充了[矢量加径向的二阶密度](../gauge/density.md#定理)，后者只在 $1+\mu>3$ 起才非零。结论是弱电荷极限的密度，不判定单个模型有无绝对连续谱。[首个聚点趋于三](tri.md#结论)另用了因果性，不能只由 (1) 推出。

## 两个不同大小的矩误差

把 (3) 在整份低频域的推前记为 $\rho_3$。用[平面零动量权](../gauge/branch.md#零粗格空间动量)
$$
    W(M)=\frac{|w(0)|^2}{d^2}\frac M2 L(M)^2 e^{-2dM},\qquad
    D_m(M)=2\cosh(dM)-2\cosh(dm).
$$
[三线公式 (2)](cut.md#结论)中的主项恰为
$$
                  e^4\int W(M)D_1(M)^2 e^{-(t-2d)M}\,d\rho_3(M).
$$
取固定足够大的 $n_0$，记
$$
     b_e(M)=W(M)D_{m_J}(M)^2 e^{-(n_0-2)dM},
 \qquad b_*(M)=W(M)D_1(M)^2 e^{-(n_0-2)dM}.
$$
实际轻壳被 $b_e$ 精确消去。由[单流余谱的空段](proca.md#结论)，对每个固定小 $\delta>0$，在充分弱电荷时，两份加权谱支在 $[3-\delta,\infty)$。经
$$
                     x=\exp[-d(M-3+\delta)]\in[0,1]
$$
把 $e^{-4}b_e\,d\rho_e$ 和 $b_*\,d\rho_3$ 分别推前，记为 $\nu_e,\nu_*$。用[三线分离 (1)](triple.md#要分开的系数)及[三线系数 (2)](cut.md#结论)，取 $t=(n_0+k)d$，有
$$
   \left|\int x^k\,d(\nu_e-\nu_*)\right|
            \le C_\delta\big(e^{-2}\exp(-d\gamma k)+e^\sigma\big),
                 \qquad k\ge0 .                                  \tag{4}
$$
$\gamma,\sigma>0$ 可取与 $\delta$ 无关。$e^{-2},e^\sigma$ 都为电荷幂。第一项在固定 $k$ 有发散代价，不能在此直接用固定各阶矩的收敛。

## 高次起步且近一处平坦的权

令 $\ell=-\log(e\sqrt d)$。先选常数 $B$ 使 $d\gamma B>3$，再取充分小的 $v>0$，设 $n=\lceil B\ell\rceil,m=\lfloor v\ell\rfloor$。考虑
$$
                 Q_\ell(x)=x^n\sum_{j=0}^m
                                \binom{n+j-1}{j}(1-x)^j .
$$
它在 $[0,1]$ 介于零与一之间，恰为 $n+m$ 次独立成功概率 $x$ 的试验中至少成功 $n$ 次的概率，按第 $n$ 次成功的位置分组即可。令 $x_0=B/(B+v)$，则在 $x>x_0$ 的任意紧段上一致趋于一，在 $x<x_0$ 的任意紧段上一致趋于零，由二项方差估计即可。

所有非零幂次至少 $n$，系数绝对和至多
$$
              (m+1)2^m\binom{n+m}{m}
                     \le \exp\big((C_B v+v\log(1/v))\ell
                                                   +o(\ell)\big),
$$
最后用阶乘下界。故可先于 $\delta$ 选 $v$，使此指数率小于 $\min(1,\sigma)/2$。对每个固定整数 $j\ge0$ 将 (4) 用于 $x^j Q_\ell$，得到
$$
                   \int x^j Q_\ell\,d(\nu_e-\nu_*)\longrightarrow0 .
$$
$j=0$ 给 $\int Q_\ell\,d\nu_e$ 一致有界；其余各阶和多项式逼近允许换成任意连续测试。选择 $\delta$ 和 $\eta$ 小到 $\exp[-d(\delta+\eta)]>x_0$。在 $M\in[3-\delta,3+\eta]$ 内，$Q_\ell$ 一致趋于一，故该段对应的 $\nu_e$ 质量一致有界，支在此处的连续测试积分可去掉 $Q_\ell$。在该质量段 $b_e\to b_*$ 一致且有共同正下界。回到原变量并除掉权，得 (1) 中的推前式。低于 $3-\delta$ 的测试部分对两份加权谱均无贡献。

## 密度在起点的展开

令 $q=(q_1,q_2)\in\mathbb R^4$，
$$
       \Lambda=3+|q_1|^2+|q_2|^2+q_1\cdot q_2+O(|q|^4)
                      =3+q^\mathsf T A q+O(|q|^4).
$$
$\sqrt{\det A}=3/4$。极化在零处只剩两种空间基向量。三份均为方向 $1$ 时内和为 $3/(\mu^2-4)$，仅一份为方向 $1$ 时为 $1/(\mu^2-4)$，其余为零。所以
$$
                  S(0,0)=\frac{12}{(\mu^2-4)^2}.
$$
(3) 的系数在零处为 $3/(8(\mu^2-4)^2)$，附近是实解析偶函数。取 $z=A^{1/2}q$ 后按四维极坐标积分。每方向都有 $\Lambda-3=|z|^2+O(|z|^4)$，径向导数为 $2|z|+O(|z|^3)$，余项一致。因此推前有连续密度，起始 Jacobian 因子为
$$
                   \frac{4}{3}\cdot
                    \frac{2\pi^2}{2(2\pi)^4}h
                                =\frac{h}{12\pi^2}.
$$
乘上系数即得 (2)，亦得紧靠起点处的严格正性。
