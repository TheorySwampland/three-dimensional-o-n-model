# 只给内球通量时的统一接合

**分析引理，研究推导待复核。** 接[定层点核](nucleus.md)。以下需要一个不依赖点核内部的版本。给定一个有限、旋转不变的凸函数 $A$，满足
$$
 |z|^2/(2C)\le A(z)\le (1+\alpha)|z|^2/(2C)+D_\alpha
              \quad\text{对每个 }\alpha>0,\qquad
                A(z)\sim a_*|z|^{3/2}\quad(z\to0),                 \tag{1}
$$
其中 $0<C,a_*<\infty$。这些是假设，包括齐次 GG 尚未证明的小密度律。在球中以 $y$ 为坐标，$r=|y|$，$\omega=y/r$，给定实荷 $b\ne0$，置 $g=b\omega/(4\pi r^2)$。

## 内球可读任意细节

固定 $M_0<\infty$。取 $0<\sigma<1/8$，$\sigma$ 可以任意小。用 $M\ge1$ 表允许的余场上限，$\sigma^2M\le M_0$。在 $B_\sigma$ 上给定任意 $w_0\in L^\infty$，无散且 $|w_0|\le M$。令 $s>4$，在 $B_s$ 上取满足
$$
         \operatorname{div}w=0,\qquad |w|\le M,\qquad
                         w=w_0\ \text{于 }B_\sigma
$$
的场。对外环费用 $\int_{\sigma<r<s} A(g+w)$，记极小值为 $m_s(w_0)$。存在性由弱星紧性与凸下半连续性，非空性见下文。
则一致于 $\sigma,M,w_0$，
$$
   \boxed{\quad
       \inf_{\substack{w\ \text{如上}\\ w=0\text{ 在球壁邻域}}}
                   \int_{\sigma<r<s} A(g+w)
                              =m_s(w_0)+o_{s\to\infty}(1).
        \quad}                                                      \tag{2}
$$
若一份可行场费用至多为 $m_s(w_0)+H$，$H\ge0$，还有
$$
                \int_{B_s}|g+w|
                      \le C_0\left[1+H^{1/2}
                            +s(1+H+\log s)^{2/3}\right].             \tag{3}
$$
$\sigma$ 很小时直接用上确界去估计整个外环会给出发散费用。以下只须在中间取得一道统一的一阶积分估计和半径一以外的费用控制。

## 少于整份径向平方能的接续

对几乎每个 $p$，$f(\omega)=w(p\omega)\cdot\omega$ 是该半径的法向迹，均值为零。这由对可数稠密角向测试沿半径分部积分得到。也可在给定内球的外沿使用弱星法向迹，因 $r^2\int f(r,\omega)\phi(\omega)d\omega$ 对光滑 $\phi$ 在远离零的半径上有一致 Lipschitz 界，且每一截面的模上界为 $M$。

令 $t=\log(r/p)\ge0$，$Q=\nabla_{S^2}\Delta_{S^2}^{-1}$。记 $C_1$ 为 $Q$ 在 $L^\infty$ 的界，核仅有可积的距离倒数奇性。取非负光滑 $\zeta$ 支在 $1<t<2$，积分为一，$\gamma(t)=\lambda\zeta(t)$，$h(t)=\exp(-\int_0^t\gamma)$。使用欧氏分量写
$$
      W(r,\omega)=e^{-2t}h(t)\left(f(\omega)\omega+
                                          \gamma(t) Qf(\omega)\right).
$$
$\operatorname{div}W=0$，在 $r=p$ 只需法向连续。$\lambda>0$ 充分小时 $\|W\|_\infty\le M$，因切向项只出现在 $t\ge1$。这也直接给可行场。

更重要的是，$\|Q f\|_2^2\le\tfrac12\|f\|_2^2$，从而
$$
       \int_{r>p}|W|^2\,dy
        \le p^3\|f\|_2^2\int_0^\infty e^{-t}h(t)^2(1+\gamma^2/2)\,dt.
$$
积分在 $\lambda=0$ 为一，导数为 $-2\int_0^\infty e^{-t}\zeta(t)dt<0$。固定一份充分小的正 $\lambda$ 后得到严格小于一的因子。

还可在 $r=1$ 前截断。将 $h$ 在 $\log(1/p)-2<t<\log(1/p)-1$ 平滑降到零，把 $h\gamma$ 一同改为 $-h'$。若 $p\le p_0$，$p_0$ 充分小，则法向、散度及上确界条件均保持，上述积分只多付 $O(p)$。故可固定 $\theta<1$，使
$$
             \int_{p<r<1}|W|^2\le \theta p^3\|f\|_2^2 .             \tag{4}
$$

## 从内到外的平方尾

写 $E(p)=\int_{p<r<1}|w|^2$。在 $p\le p_0$ 处以 (4) 的场替换其外部，再保持余场为零直至 $s$。$1<r<s$ 处的费用只减，因为每层通量固定且 $A$ 旋转不变。

在 $p<r<1$ 内，两份余场与 $g$ 的交叉积分各为零。用原场相对极小值只有 $H$ 的损失及 (1)，取 $\theta'=(1+\alpha)\theta<1$，得
$$
 \begin{aligned}
     E(p)&\le \theta' p^3\|f\|_2^2+C_2(H+p^{-1})\\
          &\le -\theta' p E'(p)+C_2(H+p^{-1})
                      \qquad(\sigma<p<p_0).
 \end{aligned}
$$
先在 $\sigma$ 处用 $\|f\|_2\le \sqrt{4\pi}M$，得到 $E(\sigma)\le C_3(H+\sigma^{-1})$，其中用到 $\sigma^2 M\le M_0$。在区间内乘积分因子 $p^{1/\theta'}$，$1/\theta'>1$ 保证
$$
                     E(p)\le C_4(H+1/p).
                                                                    \tag{5}
$$
$p_0\le p\le1$ 用单调性，$\sigma>p_0$ 时直接用 $M$ 有界。每个 $p<r<2p$ 环上用 Cauchy，向内按二进求和，连同 $B_\sigma$ 内粗界，便得 (3) 的单位球部分。

若 $\sigma<p_0/2$，在 $p_0/2<p<p_0$ 依 (5) 取切面，使截面余场平方积分为 $O(1+H)$，再以 (4) 截断即得
$$
          \int_{1<r<s}\big[A(g+w)-A(g)\big]\le C_5(1+H).            \tag{6}
$$
$\sigma\ge p_0/2$ 时从 $\sigma$ 取径向接续，在足够大的固定半径前平滑降到零，如 (4) 的构造，保持上确界，径向场外的附加成本有固定上界。若 $s$ 更小可直接限制该试场。因此 (6) 仍然成立。由 (1)，$1<r<s$ 的径向费用至多 $C_6(1+\log s)$，$A$ 控制 $|g+w|^{3/2}$ 的积分，用 Hölder 得 (3)。

## 外部余场的截断

最后取 $H=0$。按[找到近径向的环](nucleus.md#找到一段接近纯径向的环)，由 (6) 可选 $s^{1/4}\le p\le s^{1/2}$，在 $1<|z|<2$ 上
$$
           \int\!\left(|p^2 w(p z)|^{3/2}
                              +p^{-1}|p^2 w(p z)|^2\right)dz=o(1).
$$
取 $q\in(p,2p)$，令 $f=w(q\omega)\cdot\omega$，可使
$$
               q^3(\|f\|_{3/2}^{3/2}+\|f\|_2^2)=o(1).
$$

从 $q$ 作 (4) 的延拓，使用固定倍的外截断，直到 $q/p_0$ 前余场已为零。全程上确界仍为 $M$ 以内。$Q$ 在 $L^{3/2},L^2$ 都有界，故所加余场 $W$ 有 $\int(|W|^{3/2}+|W|^2)=o(1)$。用 (1) 的两种增长阶及凸组合，如[切换环](nucleus.md#找到一段接近纯径向的环)的证明，这段的费用比纯径向多 $o(1)$。更外费用只减，证得 (2)。逼近用到的环选择仅由 (6) 右端的共同常数决定，因而不需给内球输入的紧性或极限律。
