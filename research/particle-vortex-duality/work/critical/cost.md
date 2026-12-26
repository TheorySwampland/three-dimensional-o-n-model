# 有界局部带荷操作的实时间能量代价

**研究推导，待复核。** 取[全尺度测量的平均磁能](global.md#动态测量的平均磁能)的条件。设 $A$ 是有界局部算子，支在以原点为中心半径 $d$ 的实时间双锥内。这里 $d$ 只指双锥半径。要求
$$
       U(\theta) A U(\theta)^*=e^{ib\theta}A,\qquad
       e^{i\theta Q_R} A e^{-i\theta Q_R}=e^{ib\theta} A
                                           \quad (R\ge C_0 d)
$$
对某个非零整数 $b$。例如在 $p\le1$ 时，取该双锥内磁场及磁通的酉群生成的局部代数，再作内部转角的 $b$ 次 Fourier 投影。[局部电荷](operator.md#结论)即给第二式。这类算子与其严格类空平移及伴随交换。

## 结论

若 $A\Omega\ne0$，写
$$
     v=A\Omega/\|A\Omega\|,\qquad M=\|A\|/\|A\Omega\|\ge1 .
$$
则
$$
   \boxed{\qquad
       d\|H^{1/2}v\|^2
          \ \ge\ c\, |b|^{3/2}
                     \min\{1,b^2/M^2\}.
       \qquad}                                                     \tag{1}
$$
尤其对局部等距的移荷算子有 $c |b|^{3/2}$。这里不要求存在有限能量的等距移荷操作。一般局部制备若成功振幅比算子范数小得多，(1) 保留这笔损失。

## 局域性给低能权上界

先取任意有界自伴局部算子 $B$，同样支在半径 $d$ 的双锥，$E_\Omega B=0$。写 $\mu$ 为 $B\Omega$ 的能量、动量联合正谱。正谱锥与真空唯一性给 $|k|\le E$、$\mu\{E=0\}=0$。对 $0<\lambda\le 1/d$ 有
$$
                  \mu\{E\le\lambda\}\le C d\lambda\|B\Omega\|^2 .
                                                                    \tag{2}
$$
这是实时间论证，只用两空间维。取实偶光滑紧支函数 $\eta$ 使 $\widehat\eta\ge0$ 且在 $[-1,1]$ 至少为一，例如短窗与其反射卷积再乘常数。对
$$
 C(t,x)=\int\big(e^{iEt+ik\cdot x}-e^{-iEt-ik\cdot x}\big)
                                                      d\mu(E,k)
$$
按 $-d^{-1}\eta'(t/d)/i$ 取时间积分，选择符号使结果的空间谱为
$$
                \int d E\,\widehat\eta(d E)
                        \big(d\mu(E,k)+d\mu(E,-k)\big).
$$
这里 $d E$ 在 $\widehat\eta$ 外是半径乘能量。原函数是交换子的真空矩阵元，支在 $|x|\le |t|+2d$，故积分后支在半径 $C d$ 的盘，模至多 $C\|B\Omega\|^2$。于是上述非负空间谱有密度上界 $C d^2\|B\Omega\|^2$。在 $|k|\le\lambda$ 积分，能量介于 $\lambda/2$ 和 $\lambda$ 时权重至少 $d\lambda/2$，得该能带的 (2) 型上界。对二进能带求和即证。

## 截断荷的误差

取 $B=A^*A-\|A\Omega\|^2 I$，于是
$\|B\Omega\|\le\|A\|\|A\Omega\|$。由 (2) 和[法向流单腿 (3)](global.md#单腿的谱估计)，
$$
             |(B\Omega,Q_R\Omega)|
                    \le C\|B\Omega\|\sqrt{d/R}\qquad(R\ge d).
$$
在 $H\le1/R$ 用 (2)，随后以 $2^j/R$ 分带。第一因子至多支付 $C2^{j/2}\sqrt{d/R}$ 乘原范数，高于 $1/d$ 也可如此上界。第二因子有任意幂 $2^{-j}$ 的下降，故可和。

由局部酉公式，$A\Omega$ 属于 $Q_R$ 的算子域，且
$$
           |(v,Q_R v)-b|
                    =|(B\Omega,Q_R\Omega)|/\|A\Omega\|^2
                    \le C M\sqrt{d/R}.
$$
取 $R=C_1 d\max(1,M^2/b^2)$，使误差至多 $|b|/2$。若 $v$ 有限能量，用[动态型界 (4)](global.md#动态测量的平均磁能)即有 (1)，无限能量时结论自动成立。
