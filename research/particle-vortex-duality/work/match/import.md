# 在临界 XY 真空的方片中局部置入另一份状态

**条件定理，研究推导待复核。** 取[真实临界荷与流](../current/harmonic.md)的假设，即非零全格距共形磁极限、$1/2<\Delta<1$、标准柱界与单盒预测 (P)。以 $S=(-1/2,1/2)^2$ 记单位正方形，$W\to\infty$。下面的代价允许另一份状态在无穷空间上与真空不等价。

## 电荷及平均

记 $\mathcal N(O)$ 为[真空实时间磁场与角流](../insertion/strong.md)在 $O$ 里生成的代数。用有序重构，按[互离点词](../current/harmonic.md#互离点的识别)在纯磁空间内工作。用 $H\ge0$ 表时间生成元，用 $Q$ 表使 $Z$ 升一的整数荷，$\Omega$ 为真空。取非负紧支光滑时间核 $u$、空间核 $\rho$，各积分一。按[电荷交换子 (1)](../insertion/charge.md#局部电荷)取符号。记
$$
        J=Q_{\rho,u},\qquad
        J_W(f)=Q_{\rho*f(\cdot/W),u}
              =\int_{\mathbb R^2} f(x/W)\tau_x(J)\,d^2x ,
$$
其中 $\tau_x$ 表空间平移，卷积中先放大 $f$ 再同原核卷积。末式先在光滑能量域使用。

对任意实紧支光滑 $f$，有
$$
 \begin{split}
       J_W(f)-H &\le W^2\left(c_*\int |f|^3+o_W(1)\right),\\
               \|J_W(f)\Omega\|&=o(W^2).
 \end{split}                                                        \tag{1}
$$
第一式为型不等式，按[一步切线 (4)](spin.md#取连续极限)对同一窗平移并平均，允许任一正的质量一时间平均。真空均值零，空间平移在真空外无不变向量。后一点也可直接由磁有序点词的径向真空孤立及远移聚簇得到。对单一向量 $J\Omega$ 作平移平均即给第二式。

以下还使用这两个事实。

* 对任一固定光滑时空读数 $J$ 有 $|J|\le C_u(\rho)(1+H)$。确实[能带界 (2)](../insertion/strong.md#从板读出实时间算子)给出平方的型界，取平方根。故上述卷积也在 $H$ 型域上逐向量成立，按绝对一阶矩支配延拓。
* 若 $\chi$ 在 $(1+2\eta)\overline S$ 上等于一，$\eta>0$，$O_W$ 位于 $(1+\eta)W S$、时间宽 $o(W)$ 内，则 $J_W(\chi)$ 对 $\mathcal N(O_W)$ 实现总荷作用。由[局部酉式 (3)](../insertion/strong.md#电荷的局部酉实现)逐小双锥使用，$W$ 充分大即可。

## 允许只知道总能量差

固定 $\mu\in\mathbb R$，在任意辅助空间取 $K\ge0$ 和单位向量 $\xi$，可带恒等作用的计数标签。写
$$
          D=(H-\mu Q)\otimes1+1\otimes K .
$$
按强交换的联合谱定义，不要求 $D$ 有下界。设 $B$ 是一列收缩，即
$\sum_i B_i^*B_i\le 1$，每一项在 $\mathcal N(O_W)$ 与辅助空间全代数的空间张量积内。写
$$
       \psi=B(\Omega\otimes\xi),\qquad p=\|\psi\|^2,\qquad
                          \psi\in\operatorname{Dom}(D_+^{1/2}).
$$
则 $H,K,|Q|$ 在 $\psi$ 上都有有限期望。取任意上述 $\chi$，并取实光滑 $g$ 紧支在 $S$ 内，有
$$
 \boxed{\quad
   \langle D\rangle_\psi\ge
        \langle K\rangle_\psi+\langle J_W(g)\rangle_\psi
        - p c_* W^2\int |\mu\chi+g|^3 - o(W^2).
 \quad}                                                             \tag{2}
$$
各期望未归一。误差一致于 $B$ 及辅助空间。在大面积极限中，$\chi$ 的支撑可随 $\eta\downarrow0$ 降至单位方形。

**证明。** 用第一份的内部旋转对 $B$ 作荷 $n$ 的 Fourier 投影，得 $B_n$，记 $\psi_n=B_n(\Omega\otimes\xi)$。这就是 $\psi$ 在 $Q=n$ 上的分量。由 Parseval 有 $\sum B_n^*B_n\le1$，列标也在左边收缩。各 $\psi_n$ 在 $H,K$ 的型域内，因为在该扇区 $H+K=D+\mu n$。局部旋转给
$$
        J_W(\chi)\psi_n
             = n\psi_n+B_n(J_W(\chi)\Omega\otimes\xi).
$$
这是酉群等式在真空上的微分。右边末项的平方范数求和为 $o(W^4)$，从而与 $\psi_n$ 的配对绝对和是 $o(W^2)$。

先在 (1) 用 $f=\pm(2|\mu|+2)\chi$，按 $n$ 的符号取正负。对任一有限批 $n$ 相加得到
$$
     \sum_n\left(
       \tfrac12\langle H\rangle_{\psi_n}
         +|n|\|\psi_n\|^2+\langle K\rangle_{\psi_n}\right)
                  \le \langle D_+\rangle_\psi+C W^2.
$$
这证明可积性。现在用 (1) 的 $f=\mu\chi+g$。$\tau_x J$ 保持电荷，故对 $n$ 求和还原其期望。消去 $\mu Q$，得到 (2)。整个截断论证没有用驻定性。
