# 把两份小壁保留到整个镜像比较结束

**研究推导，待复核。** 用[不配准的整盒比较](input.md)，保留 $\alpha,x,\delta,k,h,R$。以下把[两处镜像](../extended/reflection.md)与[多道薄壳](../equator/detector.md)同时使用。目的在于使[双端展开](../equator/remainder.md)中某个局部事件的真实概率只乘**完整的一对**镜像的真实概率，而其余项同时乘两枚小壁范数。这样在重复估计中不留原距离的固定次幂作为误差下限。

固定一个层号 $j$，当前层以格胞宽为一。设 $0\le E\le1$ 是 $B_{h^\delta}$ 上任意字母函数，$q(E)$ 暂不受限。镜面通过格胞中心，距原点 $l$ 个格胞，记反射为 $\vartheta_l$，令
$$
        F=E\,\vartheta_l E,\qquad f=p_j(F).
$$
私有数均按同一实际通道取，两个支撑在相反侧。取任意
$$
      2\delta\le t<t'\le3\delta,\qquad
      s=h^t,\qquad h^{(t+t')/2}/2\le l\le 2h^{t'}.
$$
去到 $j-k$ 层，以细格为一。两份读数中心为 $0$ 和 $2D e_3$，$D=hl$，各支在半宽 $C h^{1+\delta}$ 以内。令
$$
       u=m_{hs}(E),\qquad
       v=\sup_{i\in I}m_{s,i}(\mathbf1_{D_i}) .
$$
$D_i$ 用[小参照事件 (4)](input.md#多壳处理的取值)，在这一细层为 (2) 中各 $V_i$ 选取。所有半宽在同一原格取整。$u$ 正是第 $j$ 层以自身格胞计的 $m_s(E)$。

## 结论

有 $\zeta>0$ 只依赖上述 $\alpha,x,\delta$，对任意大的固定 $A$ 有
$$
          \boxed{\qquad
                  f\le 4q(F)+d^\zeta (u^2+uv)+d^A .
                \qquad}                                             \tag{1}
$$
多壳的目标 $B$ 任取，(2) 和 (4) 中的例外幂可先增大。$t,t'$ 的间隔可以任意小而固定。它不进入 $\zeta$。

在中央细盒 $\Lambda=B_{8R}$ 中，经共同的 $k$ 步可以读全份 $F$，因为 $D=o(R)$。以下 $p$ 表细层及这次共同通道。由 $p-q=(p+q)g_\Lambda$，对 $q$ 一侧用 $|g_\Lambda|\le1$。对 $p$ 一侧使用[整盒检验 (2)](input.md#共同上盖)，得
$$
       f\le2q(F)+C d^{1/3} f+
               C p(F\mathbf1_O)+C\sum_{i\in I}p(F V_i)
                       +O(d^{A+2}).                                \tag{2}
$$

## 整对的壁费用

真实中心在任一格点时按平移定义 $m$。在宽 $4D$ 的整对壁上有
$$
                      m_{4D}(F)\le C u^2.                            \tag{3}
$$
左边是半宽 $16D$ 的自由盒中 $F$ 的期望。先在两个各以读数为中心、半宽 $hs$ 的小壁上作预测，再在这自由盒中[同时切出两只四倍自由盒](../transmission/finite.md#一份真场上的多盒)。因 $hs/D=s/l=o(1)$，切口与所读壁有各自固定比例的余量，总常数共同。两处各自的原格核在小壁内相同。第二份在自由盒下的费用也为 $u$，因为空间反射保持规则。该论证只对两只不交格胞集用独立私有数。

因此由[外乘子的全格式](../equator/remainder.md#一枚外部乘子)及 $p(O)\le2d^{1/5}$，
$$
              p(F\mathbf1_O)\le C\mathscr L d^{1/5}f
                         +C(D/R)^\alpha u^2+O(d^{A+2}).
                                                                    \tag{4}
$$
这一式避免在 $F$ 上重新付 $\sqrt{p(F)}$。

对 $|i|_\infty>512D$，直接以 $F$ 作[多壳替换 (4)](input.md#多壳处理的取值)的外乘子。用[两侧有号余项 (2)](../equator/remainder.md#互离两盒)，
$$
       p(F V_i)\le C(\mathscr L^2 d^{2/5}+d^{1/4}) f
             +C(Ds/|i|_\infty^2)^\alpha u^2 v+O(d^{A+2}).
                                                                    \tag{5}
$$
远区第二项之和至多 $C D^{3-\alpha}s^\alpha u^2$，因 $v\le1$。

## 与一枚镜像相碰

若 $|i|_\infty\le512D$，取离 $i$ 较远的一枚镜像为 $E_b$，余下的一枚记 $E_a$。$E_b$ 的中心距 $i$ 至少 $D$。在 $E_a$ 的末层字母中投掉祖先与 $i+B_{2h}$ 相交的位，取所有续字下函数的最大值 $E_a^+$。令
$$
                     F^+=E_a^+ E_b .
$$
所擦去的位数有固定上盖。$F^+$ 既不使用相应块的真角，也不使用其私有数。由[末步正底](../rarity/guard.md#两种可丢弃的坏事件)，
$$
                      F\le F^+,\qquad p(F^+)\le C f .
$$
确实可先条件于末步的输入和其余输出，取到最大值的任何一次续字的条件概率有共同正下界。这里没有抛掉 $E_a$ 后单独估计 $p(E_b)$。

先用 $F^+$ 作 (4) 型多壳替换的外乘子。再将 $D_i$ 在半宽 $h$ 的原格壁上预测，由[有界项和余项 (1)](../equator/remainder.md#内侧的分解)分解成 $B_i+U_i$。两者分别有
$$
          \|B_i\|_\infty\le C\mathscr L d^{2/5}+d^{A+2},\qquad
          m_{h,i}(U_i)\le C(s/h)^\alpha v+d^{A+2}.
$$
有界项直接配完整 $F^+$。只在余项取绝对值后才去掉 $E_a^+$，保留 $\vartheta_l E$ 或 $E$ 中较远的 $E_b$。这给
$$
 \begin{aligned}
       p(\mathbf1_{D_i}F^+)
          &\le \|B_i\|_\infty p(F^+)+p(|U_i|E_b),\\
       p(|U_i|E_b)&\le C m_{h,i}(U_i)\,u .
 \end{aligned}                                                       \tag{6}
$$
后一步给 $E_b$ 的 $hs$ 壁，再同时切两只四倍盒，因为 $h+hs=o(D)$。故近区
$$
       p(V_i F)\le C(\mathscr Ld^{2/5}+d^{1/4}) f
                         +C(s/h)^\alpha uv+O(d^{A+2}).
                                                                    \tag{7}
$$
这样做使求和后保留全部的体积收益，允许 $f$ 比 $d$ 的任一事先指定幂都小。

## 费用的指数

(5) 和 (7) 中乘 $f$ 的项合计为 $o(f)$，由 $R^3d^{1/4}\mathscr L^2=o(1)$。余项系数分别用
$$
 \begin{aligned}
     (D/R)^\alpha&\le C d^{\alpha(1/20-x(1+3\delta))},\\
     D^{3-\alpha}s^\alpha&\le C h^{3-\alpha+3\alpha\delta},\\
     D^3(s/h)^\alpha&\le C h^{3-\alpha+(9+3\alpha)\delta}.
 \end{aligned}
$$
各有严格的正 $d$ 幂。吸收固定系数，按 (2)–(7) 得 (1)。
