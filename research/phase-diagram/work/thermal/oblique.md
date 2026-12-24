# 斜轴冻结下的三参数压强与变温

跟随[斜轴外记录](hidden.md)的有序点、坐标、原场 $H\ge0$。这里允许 $0\le s\le1$，$a=sM(H)$，$E$ 为 $X,W$ 张成的 $k$ 维子空间。按原物理态抽取 $r_i=|P_E s_i|$。固定这份表后的方向压强为 $f(t,u)$，指数为
$$
    t\sum_{ij}r_i r_j n_i\cdot n_j+
                   (sH+u)\sum_i r_i n_i^X,\qquad n_i\in S^{k-1}.
$$
每点自由盒极限几乎处处存在且非随机，由[冻结压强的铺砌](frozen.md#压强极限和条件表示)。下文常数依赖原模型的固定有序 $\beta,N$。研究推导，待复核。

## 结论

令 $0<h\ll1$，$0\le H\ll1$。在这些参数和角度上一致，有
$$
 \boxed{\begin{aligned}
  f(\beta,h)-f(\beta,0)-a h&\asymp B_k(h),\\
  \partial_h^{\pm} f(\beta,h)-a&\asymp B_k(h)/h ,
 \end{aligned}}                                                       \tag{1}
$$
其中
$$
 \boxed{\begin{aligned}
  B_1(h)&=\min\{h^{6/5},\ h^2/(H+s^4)\},\\
  B_k(h)&=\min\{h^{6/5},\ h^2/H,\ h^2/[s^2\sqrt{H+h/s}]\},
                                 && 2\le k\le N-1 .
 \end{aligned}}                                                       \tag{2}
$$
分母为零的项取正无穷，最后一项在 $s=0$ 也取正无穷取值。在 $H=0$、$h=o(s^5)$，符号图扣去切线后为 $h^2/s^4$ 阶，方向至少二维时为 $(h/s)^{3/2}$ 阶。$s\ll h^{1/5}$ 时两者都回到[横向临界指数五](frozen.md)。

设 $P_v(h)=f(\beta+v,h)-f(\beta+v,0)$，$|v|$ 充分小。方向图**单独变温**时有
$$
 \boxed{\begin{aligned}
    P_v(h)-a h&\le C(B_k(h)+v^2),\\
    |P_v(h)-P_0(h)|&\le C|v|\sqrt{B_k(h)}
                          &&(|v|\le\sqrt{B_k(h)}/2).
 \end{aligned}}                                                       \tag{3}
$$
特别在 $H=0$ 时，$m_k(t)=\partial_{h,+} f(t,0)$ 满足
$$
 \begin{aligned}
    m_1(\beta+v)-a&\le C\min\{|v|^{1/3},\ |v|/s^2\},\\
    m_k(\beta+v)-a&\le C\min\{|v|^{1/3},\ |v|^{2/3}/s\}
                                             &&(k\ge2).
 \end{aligned}                                                        \tag{4}
$$
例如 $v>0$，$k=1,2$ 时左边还非负。这里固定了原来的整张记录，未包含真实变温时记录律变化的贡献。

## 共同的补偿

令 $p(w)$ 是原物理模型的压强，$w$ 表示沿一根轴的场长。与[横轴补偿 (8)](frozen.md#纵场补偿给同阶上界)相同，对任意 $U\ge0$ 有
$$
 \begin{aligned}
 0\le f(\beta,h)-f(\beta,0)-a h
 &\le p(w)-p(H)-M(H)(sh+cU),\\
          w&=\sqrt{(H+sh+cU)^2+(ch-sU)^2}.
 \end{aligned}                                                        \tag{5}
$$
这是在条件指数矩中补进可见的 $U\sum Y_i$。以下统一写
$$
    p(w)-p(H)-M(H)(w-H)
           \le C(w-H)^2/\sqrt{w}
                           \qquad(w\ge H)
$$
由[有序纵向系数 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)及沿正场两次积分得到，零场端用连续性。

当 $s>0$ 取 $U=ch/s$，合场沿 $T$，$w=H+h/s$，给最后一项的上界，只在 $s\ge h^{1/5}$ 时需要。$H\ge h^{4/5}$ 时取 $U=0$，$w-H-sh\le h^2/(2H)$，$w-H\le h$，得 $Ch^2/H$。在 $s\le h^{1/5},\ H\le h^{4/5}$ 时，取 $U=h^{4/5}$，则 $w\asymp h^{4/5}$，$w-H-sh-cU\le C h^{6/5}$。在其余区域，要得 $Ch^{6/5}$ 可直接用已给的较小上界。

还须说明 $s<h^{1/5}$、$H\gg h^{4/5}$ 时最后一项不会更小。此时 $s^2\sqrt{H+h/s}\le s^2\sqrt H+s^{3/2}\sqrt h\le2H$。$s\ge h^{1/5}$ 时若 $H<h^{4/5}$，无需 $h^2/H$ 一项。合起来便是 $k\ge2$ 所需上界。

## 一根符号时的二次上界

在正场二次幂大周期图，以 $\mathcal U$ 记录 $X$ 以外的全部坐标。给定记录后，沿 $X$ 的符号为铁磁 Ising，原场 $sH r_i$ 非负。在 $s>0$ 时，用[三阶预测](predict.md#可见的多项式)在有限图上对整个周期盒求和，得到
$$
           \mathbb E\operatorname{Var}\left(\sum X_i\mid\mathcal U\right)
                                \le C |\Lambda|s^{-4}.
$$
这里 $n\asymp s^{-2}$，先固定 $s,H$ 再送图增大，故满足该证明的尺寸条件。由 Ising 的 GHS 不等式，沿非负权 $r_i$ 再加场时，条件总和的方差不会增大。因此压强扣切线的增量至多 $C h^2/s^4$。这是条件对数矩在周期图上的平均。要传到冻结压强，先把周期图切成固定大块，切边每点误差至多 $C/l$，$l$ 为块长，固定 $l$ 后只需环境有限窗收敛，最后送 $l\to\infty$。$H=0$ 再用同一论证从正场逼近。合并 (5) 得 $B_1(h)$。

## 由块涨落产生压强

下界只用 $k=1,2$。若 $k>2$，补看 $k-2$ 个 $W$ 坐标，在条件对数矩中用 Jensen 即将下界归到 $k=2$。仍在正场周期图上工作，$\langle\cdot\rangle_r$ 为条件方向期望，$B_R$ 是边长 $R$ 的格立方体，$S_R=\sum_{B_R}X_i$。则
$$
  f(\beta,h)-f(\beta,0)-a h
   \ge R^{-3}\limsup \mathbb E
        \log\left\langle e^{h(S_R-\langle S_R\rangle_r)}\right\rangle_r .
                                                                    \tag{6}
$$
右侧先取足够大的图，$H=0$ 时还要将原场送至零。对每个固定的 $R,h$ 可依次取上极限。事实上分块指数矩按 GKS 或 Ginibre 至少是各块之积，因为每个块的指数展开为非负系数的符号单项式或余弦谐波。中心化只乘常数。未铺满边角可当作单独的块，其对数中心矩非负。左边的传递同前节。

以下将反复用简单事实。若 $D$ 是已扣条件均值的变量，$\mathbb E D^2\ge d>0$，$\mathbb E D^4\le C$，则对有界范围内的 $t>0$，
$$
                      \mathbb E\log\langle e^{tD}\rangle_r\ge c t^2 .
                                                                    \tag{7}
$$
确实取足够大固定 $K$ 后，截到 $|D|\le K$ 的二阶矩平均仍至少 $d/2$。全轴 $e^x\ge1+x$，在所用的有界区间可再加 $c x^2$。取条件期望后，截断二阶矩至多 $K^2$，故再取对数仍保留常数倍的二次项。

先用 $k=1$。取
$$
                  R\sim \eta\min(h^{-2/5},H^{-1/2},s^{-2})
$$
其中 $\eta$ 足够小。当右边趋于无穷时，在足够精细的周期逼近下有
$$
       \mathbb E\operatorname{Var}_r S_R\ge c R^5,\qquad
       \mathbb E|S_R-\langle S_R\rangle_r|^4\le C R^{10}.
$$
同[盒涨落 (5)](screen.md#从盒涨落到下界)，若 $R\to\infty$ 而 $s\sqrt R,HR^2\to0$，则 $R^{-5/2}S_R$ 无条件趋非退化高斯，$R^{-5/2}\langle S_R\rangle_r$ 非负、均值趋零、四阶矩有界，故在二阶范数趋零。按序列判据可取固定的 $\eta$。有限尺度直接用单点条件符号方差有正下界、$\mathbb E r_i^2$ 有正下界及 FKG。用 (6) 与 (7)，$D=R^{-5/2}(S_R-\langle S_R\rangle_r)$，$t=hR^{5/2}$，得到所需的 $c h^2 R^2$。右边不够一个格点时直接取 $R=1$。这证明 (1) 的符号下界。

现在设 $k=2$。若沿一列 $h,H\to0$ 时 $s^4/\max(H,h^{4/5})$ 有界，符号下界按 Jensen 即已足够，因为这时 $B_1$ 与 $B_2$ 可比。否则只需处理
$$
                s^4/\max(H,h^{4/5})\longrightarrow\infty .
$$
取 $R\sim(H+h/s)^{-1/2}$，则 $s\sqrt R\to\infty$，$HR^2$ 有界。按[隐藏横向的条件极限 (2)](hidden.md#越过角度尺度)，
$$
     D=sR^{-2}(S_R-\langle S_R\rangle_r)
$$
满足 (7) 的条件。该极限允许周期逼近，故可用于 (6)。$t=hR^2/s\le 2$，得到 $c h^2 R/s^2$ 的下界，正是所需。在 $H$ 离开零时，符号下界已足够。由任一反例列上取子列即可知常数一致。最后对压强按 $h$ 的凸性比较 $h$ 和 $2h$ 的割线，注意 $B_k(2h)\le4B_k(h)$，得 (1) 第二式。

## 条件变温

记 $e_E=\sum_{i=1}^3\nu_H(P_E s_0\cdot P_E s_{e_i})$。令
$$
                G(v,h)=f(\beta+v,h)-f(\beta,0)-v e_E-a h .
$$
由 Jensen 和条件指数矩的 Cauchy，
$$
             0\le G(v,h)\le\tfrac12 G(2v,0)+\tfrac12 G(0,2h).
$$
按[共同切线 (4)](window.md#一条共同的切线)的证明，零增场时补进所有可见坐标的键能，用原物理模型[不变量方差](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md)沿有序温度邻域积分，得 $G(2v,0)\le C v^2$。于是 $0\le G(v,h)\le C(v^2+B_k(h))$。对 $G(v,h)$ 与 $G(v,0)$ 分别在 $|v|\le\sqrt{B_k(h)}$ 上用凸性，内半区间的斜率均至多 $C\sqrt{B_k(h)}$，即得 (3)。

对 $H=0$，用 $m_k(\beta+v)-a\le C(B_k(h)+v^2)/h$。取 $h=|v|^{5/3}$ 得共同的 $1/3$ 次幂。符号图另取 $h=s^2|v|$，其余取 $h=s|v|^{4/3}$，得 (4)。$k=1,2$ 时非负场方向的压强增量随边强不减，故 $v>0$ 有 $m_k(\beta+v)\ge a$。
