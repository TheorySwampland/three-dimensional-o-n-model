# 真实格点上保留一个任意末点

**研究推导，待复核。** 接[三个磁势](capacity.md)及[格点横向报告](tile.md)。三维最近邻零场，固定 $N=3,4$，偶周期磁化率端点先取同温周期极限，假设 W，取 $3/2<\rho<2$ 的宽二荷纪录。所有结论直接在格点上成立。

## 结论

取[主窗单位](spaced.md#结论)的格盒、$K,v,\eta,n=R^3$，以 $\mu$ 给每点质量 $1/n$。同[格点尺度比较](tile.md#结论)，实窗写成密度 $u$，所对应的磁列权为 $u/\sqrt n$。记 $S_R$ 为尚未除 $\eta^4$ 的四阶型。取任意固定内紧集，窗支在该紧集上。对某个 $\epsilon>0$ 写
$$
    P(u)=\max\{\|K|u|\|_\infty,\eta^\epsilon\|u\|_\infty\}.
$$
存在仅依赖这些固定数据的 $\epsilon,C>0$，使所有逐格任意实窗均有
$$
   \boxed{\qquad
      |S_R(f,g;h,k)|\le C\eta^4 P(f)P(g)P(h)\int |k|\,d\mu .
                    \qquad}                                        \tag{1}
$$
最后一格可取 $k=n\mathbf1_{\{i\}}$。可任意选择这根末腿，也可读任意实色组合的四阶累积量，常数至多改变固定倍数。这里的额外幂截断只在另三份窗的 $P$ 内。

## 先保留一个小的最大模误差

以下将 $S_R/\eta^4$ 代入[自由端的记号](capacity.md#两次-cauchy)，把那里的 $R(h)$ 写成 $R_0(h)$。取固定光滑内支非负 $a$，在所用紧集的一座固定邻域为一。$\inf K a>c_0>0$，由普通增长得到。对 $D(h)$ 中的三份重复窗 $u$ 先要求
$$
          u\ge0,\qquad Ku\le K a,\qquad
                          \|u\|_\infty\le\eta^{-\epsilon_0},
$$
$\epsilon_0$ 固定充分小。以下可用略大的内紧集。对任意非负 $h$ 仍有
$$
        R_0(h)\lesssim\int h\,d\mu,\quad
       M(h)\lesssim R_0(h)^{2/3}D(h)^{1/3},\quad
       L(h)\lesssim R_0(h)^{1/3}D(h)^{2/3}.                        \tag{2}
$$
第一项用[光滑三腿 (1)](tile.md#结论)，其它两项只用[两块振幅和两次 Cauchy](capacity.md#两次-cauchy)。

置
$$
    \|h\|_*=\|h/(1+u)\|_\infty,\qquad
           \mathcal N(h)=\int |h|\,d\mu+\eta^c\|h\|_*
$$
其中 $c>0$ 稍后固定。对小的固定 $0<s\le1/8$，在一根横色上放精度
$$
        V=\frac{su}{Ka-s Ku},\qquad T=(I+V K)^{-1},\qquad
                           b=(I-T)h .
$$
仍有 $Ta=a-su$。不要求格点 $b$ 非负。对任意实列 $z$，
$$
   |V K z|\le C s u\|z\|_*,\qquad
            \int |V K z|\,d\mu\le C s\int |z|\,d\mu .
$$
首式因 $\|K(1+u)\|_\infty$ 有界，次式用对称性和 $\|Ku\|_\infty$ 的界。由几何级数
$$
                    \mathcal N(b)\le C s\mathcal N(h),\qquad
                          \|b\|_*\le C s\|h\|_* .                   \tag{3}
$$

对本次 $V$，用[实际报告的幂界 (2)–(3)](../harmonic/power.md#结论)。与[两份闭锥标记 (3)](tile.md#让精度随窗口增长)相同，第一份重复三次，取 $(2a,0)$，第二份改取 $(2h,0)$。在后验上三比一符号成立。逆变换后两列分别为 $(2a-su,su)$ 及 $(2h-b,b)$，逐格模至多 $C\eta^{-\epsilon_0}$ 及 $C\eta^{-\epsilon_0}\|h\|_*$。因此
$$
 \begin{aligned}
 0\le{}&\eta^{-4}s^2 S_R(2a-su,2h-b;u,u)
            +\eta^{-4}s S_R(2a-su,2a-su;u,b)\\
       &+C\eta^{a_*-4\epsilon_0}\|h\|_* .                           \tag{4}
 \end{aligned}
$$
确实先将两列各按自己的最大模上界除小，再用固定阶极化及条件误差的一次均值。$a_*>0$ 是所引报告界在四阶给出的额外幂，先由该界取得允许的精度指数及 $a_*$，再取 $\epsilon_0$ 比这两者的八分之一都小。现在固定 $0<c<a_*/2$。

令 $d_*=\sup_{\mathcal N(h)=1,\ h\ge0}D(h)$，有限性只用固定格盒。由 (4) 展开，按逐槽非负性取 $|b|$ 上控含 $b$ 的项，得到
$$
 \begin{aligned}
 D(h)\le{}&2s^{-1}L(h)+s^{-1}L(|b|)
          +2s^{-2}M(|b|)+2s^{-1}V_1(|b|)+ D(|b|)
          +C_s\eta^c\|h\|_* ,\\
          V_1(w)&=\eta^{-4}S_R(a,u;u,w)\le\sqrt{M(w)D(w)}
                                                         \quad(w\ge0).
 \end{aligned}
$$
这里 $V_1$ 是交叉项，跟报告精度 $V$ 无关。由 (2)、(3)，对 $\mathcal N(h)=1$，
$$
           D(h)\le C_s(1+d_*^{1/3}+d_*^{2/3})+Cs\,d_* .
$$
固定 $s$ 足够小并取上确界，即得
$$
             D(h)\lesssim \int h\,d\mu+\eta^c\|h\|_\infty
                             \qquad(h\ge0).                        \tag{5}
$$
即使 $\|u\|_\infty$ 发散，$C s$ 也仍可吸收，这是使用 (3) 中带 $u$ 权的原因。

## 去掉末点的最大模

固定
$$
       0<\delta<\gamma<\min(1/4,c/4),\qquad
       0<\epsilon<\min(\epsilon_0/2,\delta(3-\rho)/2).
$$
以下要求 $\|u\|_\infty\le\eta^{-\epsilon}$，并令 $\|K u\|_\infty\le c_0/2$。目标是对任意允许的格点 $i$，证明
$$
              D(n\mathbf1_{\{i\}})\lesssim1 .                      \tag{6}
$$
按 $i$ 周围半径 $2R\eta^\delta$ 的格球把 $u$ 分成近、远两部分。由[固定第四端 (2)](spread.md#固定第四端)，只须对每份各证 (6)。该步是有限图上的代数比较，不需要漂移条件。

近份将整项共同平移，在 $i$ 的 $R\eta^\delta$ 邻域平均。近份平移后由 $w=\eta^{-\epsilon}\mathbf1_{\{|x-i|_\infty\le3R\eta^\delta\}}$ 支配。由 $K_{xy}\lesssim n^{-1}d_{xy}^{-\rho}$，
$$
                \|K w\|_\infty\lesssim
                            \eta^{\delta(3-\rho)-\epsilon}=o(1).
$$
平均后的末点窗总质量一，一致范数至多 $C\eta^{-3\delta}$，因为[主窗下界 (2)](spaced.md#结论)使 $R\eta^\delta\to\infty$。故直接对 $w$ 用 (5)，由逐槽非负性得到近份的 (6)。

远份记为 $\widetilde u$，令
$$
       W(x)=\eta^{-4}S_R(\widetilde u,\widetilde u;
                                       \widetilde u,n\mathbf1_{\{x\}}).
$$
在 $i$ 起始、边长 $\lfloor R\eta^\gamma\rfloor$ 的格立方体内，可用[固定阶插值](spaced.md#固定阶的插值)在每一坐标以固定次数多项式逼近 $W$，误差 $o(1)$，其余坐标任意固定。具体只用三枚标记、一枚自由点，三份 $\eta^\epsilon\widetilde u$ 在该点的 $R\eta^\delta$ 邻域都恒零。四阶 Wick 张量就是四阶累积量，且 $S_R$ 是固定色的线性组合，故在所引插值中让误差为 $O(\eta^{6+3\epsilon})$ 即可，恢复三份标记和四阶单位以后仍趋零。这里用的是插值证明中幂次缩短的空带，未把该文对固定宏观间隙的主结论直接用在缩短的间隙上。

在三个坐标先后用[投影核读出起点](many.md#用体窗读点值)。逐步权的绝对和有固定上界，故存在支在上述立方体、逐点模至多 $C\eta^{-3\gamma}$ 的格点密度 $h$，满足
$$
              W(i)=\int W(x) h(x)\,d\mu(x)+o(1),
                                  \qquad \int |h|\,d\mu\le C .
$$
$W\ge0$，对 $|h|$ 用 (5)，得到 (6) 的远份。以上误差均可对格点及允许的窗一致选取。

最后把 $f,g,h$ 各自除以 $P$，绝对值相加再乘固定小常数用作 $u$。零窗直接去掉。逐槽非负及末点的线性给 (1)。不同配对的交换与颜色恢复只用[四阶分解](../summable/average.md#两对变量的正性)。
