# 原 GG 的恒场自由能在全部大正质量比值下的首项

**研究定理，推导待复核。** 取[物理三向恒源压强](constant.md#结论)及相应密度代价 $A(t,B)$。$t\ge0$ 是物理质量平方增量，$B$ 是单位 $2\pi$ 的实际磁密度，$H$ 是与它配对的恒源，$C=c_e^2=e^2/(4\pi^2)$。物理参数和共同反项不动，每组参数先取热力学极限，再去格距。记
$$
      J_t(B)=A(t,B)-\frac{|B|^2}{2C},\qquad
      R_t(H)=\frac C2 |H|^2-G(t,H).
$$
取[布朗闭桥密度 (1)](../diagonal/massfield.md#有质量密度)
$$
       D_t(B)=\frac1{(2\pi)^{3/2}}\int_0^\infty
             e^{-tu/2}\left(1-\frac{\pi u|B|}
                                        {\sinh(\pi u|B|)}\right)
                                               \frac{du}{u^{5/2}} .
                                                                    \tag{1}
$$
这就是[恒场积分中的面积式 (1)](hotfield.md#结论)。$D_0(B)=\eta(3/2)|B|^{3/2}/\sqrt{4\pi}$，$\eta$ 为 Dirichlet eta 函数。这里识别连续压强余项中的整个过渡，允许 $t$ 和磁密度以任意相对速率变化。此前的[大磁密度公式](../localcost/magnet.md#结论)固定 $t$ 在紧段内，[带质量的宏观算式](../diagonal/giant.md#参数和结论)另在最细格距与质量耦合的次序。

## 结论

当 $t+|B|\to\infty$、$B\ne0$，对每个支撑向量有
$$
 \boxed{\begin{aligned}
        J_t(B)&=D_t(B)(1+o(1)),\\
         H\in\partial_B A(t,B)&\quad\Longrightarrow\quad
            H=\frac BC+\nabla D_t(B)+o\big(|\nabla D_t(B)|\big).
 \end{aligned}}                                                     \tag{2}
$$
当 $t+|H|\to\infty$、$H\ne0$，等价地有
$$
 \boxed{\begin{aligned}
           R_t(H)&=D_t(CH)(1+o(1)),\\
       B\in\partial_H G(t,H)&\quad\Longrightarrow\quad
               B=CH-C\nabla D_t(CH)+o\big(|\nabla D_t(CH)|\big).
 \end{aligned}}                                                     \tag{3}
$$
零向量处函数精确为零，此处只比较余项的一阶相对误差。在全部比值下，两个函数式的**加性误差**还可取
$$
       O\big(M^{4/3}(1+\log M)^{C_1}\big),
                                                          \tag{4}
$$
其中 $M=1+t+|B|$ 或 $1+t+|H|$。特别固定 $t=0$ 时，这加强了三半次的对数余项。

## 密度侧

对 $M=1+t+|B|$ 取 $r=M^{-1/2}$，先用最近整数取 $k$，使 $B_n\to B$。由[指定整数周期的终点比值 (1)](hotatom.md#结论)、[有质量恒场行列式 (2)](hotfield.md#结论)及[真实周期的原子代价 (3)](constant.md#周期原子与大偏差)，
$$
             J_t(B)=D_t(B)+O(M^{4/3}(1+\log M)^{C_1}).
                                                                    \tag{5}
$$
当 $b=|B|\to\infty,\ t/b$ 有界时，按 (1) 的伸缩及紧性，$D_t(B)\asymp b^{3/2}$，$|\nabla D_t(B)|\asymp \sqrt b$。确实伸缩到 $b=1$ 后，径向导数严格正，且二阶导数在单位环带上有界，对 $t/b$ 在所列段上一致。由[径向公式 (2)](../diagonal/massfield.md#有质量密度)及 $t=0$ 的同次式即得。

对 $J_t$ 用[二分的斜率上界](../localcost/growth.md#余项的斜率)。因 $0\le J_t(v)\le J_0(v)$，有 $J_t(v)\le C'(1+|v|^{3/2})$，常数对全部 $t\ge0$ 一致。于是对任意单位向量 $n$、$p\ge1$ 为二的幂，
$$
       (H-B/C)\cdot n
            \le\frac1{2C}
             +\frac{J_t(B+pn)-J_t(B)}p + C'\sqrt p .
$$
取 $p\asymp b^{8/9}$，把 (5) 用于右边两项，(1) 在相应环带上二阶导数为 $O(b^{-1/2})$。故
$$
                  H=B/C+\nabla D_t(B)
                            +O(b^{4/9}(1+\log b)^{C_1}).
                                                                    \tag{6}
$$
特别误差对所有支撑向量成立。

若 $b/t\to0$，则 $t\to\infty$。按 (1) 在 $b/t$ 小处的展开，
$$
          D_t(B)=\frac{\pi b^2}{12\sqrt t}+O(b^4/t^{5/2}),
             \qquad
          \nabla D_t(B)=\frac{\pi B}{6\sqrt t}+O(b^3/t^{5/2}).
$$
两式直接用 $1-x/\sinh x=x^2/6+O(x^4)$ 及其导数，余项可在正半轴取同一上界。另一方面[小相对密度公式 (2)](highbias.md#结论)给
$$
              J_t(B)=\frac{\pi b^2}{12\sqrt t}(1+o(1)),\qquad
                  H-B/C=\frac{\pi B}{6\sqrt t}+o(b/\sqrt t).
$$
此处 $e^2/(48\pi C)=\pi/12$。故 (2) 的两式在此区域也成立。对任意列按比值再抽即得全部情形。

## 恒源侧

对任一 $B\in\partial_H G(t,H)$，亦有 $H\in\partial_B A(t,B)$。由上述二分估计取 $p\asymp 1+b$，统一地
$$
            |H-B/C|\le C'(1+\sqrt b).
$$
故 $|B|\le C'(1+|H|)$，$|H|\to\infty$ 时二者同阶。若 $t/|H|$ 在有界段，便可在 (6) 中以 $CH$ 代替导数的自变量，只付 $O(1)$ 误差。对函数值用
$$
                   R_t(H)=J_t(B)+\frac{|B-CH|^2}{2C} .
$$
由 $|\nabla D_t(v)|\le C'\sqrt{|v|}$，以 $D_t(CH)$ 代 $D_t(B)$ 至多付 $O(1+|H|)$。故 (5) 给 (4) 的恒源版本，无需限制比值。在 $|H|/t\to0$ 时仍用[小源公式 (1)](highbias.md#结论)与上面的 Taylor 式即得 (3)。

## 真实热密度

另取 $s>0$、向量 $H_0$，设 $t=M s,\ H=M H_0$，$M\to\infty$。对任意
$$
                  q\in\partial_t [P(t)+G(t,H)]
$$
有
$$
       \boxed{\quad
            \frac{q}{\sqrt M}
                   =\frac{\sqrt s}{4\pi}
                        -\partial_s D_s(CH_0)+o(1).
             \quad}                                                \tag{7}
$$
在 $s$ 的正紧段和 $H_0$ 的任意紧集上一致。确实由[无源大质量压强 (1)](../gauge/asymptotic.md#结论)及 (4)，
$$
        \frac{P(Ms)+G(Ms,M H_0)- C M^2|H_0|^2/2}{M^{3/2}}
                     \longrightarrow\frac{s^{3/2}}{6\pi}-D_s(CH_0)
$$
局部一致。左侧关于 $s$ 凸，右侧在 $s>0$ 连续可微。对固定正负差商先取极限，再让步长趋零即得 (7)。$H_0\ne0$ 时新增的热密度严格正，见 (1) 中的时间积分。由[热磁经验律的斜率读数](selection.md#导数公式)，这也适用于相应的实际切态。此处未将仅在正半轴取得的热密度结论推到 $s=0$。
