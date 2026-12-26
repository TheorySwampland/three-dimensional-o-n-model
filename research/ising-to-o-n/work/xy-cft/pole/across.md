# 远端带中性腿时的两壳相对误差

**研究推导，待复核。** 沿用[有向背景核](anchor.md)的符号和全格距磁场假设。设内端 $P=x+x'$，$x=0$，$l=1\vee |x-x'|$；外端 $Q=D+H'$，$D=y+y'$，$k=1\vee|y-y'|$，$H'$ 是 $n$ 个中性偶极，所有额外腿距 $D$ 及彼此均与 $h$ 同阶。两端相距 $R$，$h=o(R)$。无额外腿时取 $h=k$。记
$$
        B_R=b_R^2 g_h^n/\kappa_k,\qquad
        S=z+z',\quad T=w+w' .
$$
$S,T$ 各腿距 $x$ 分别与 $s,t$ 同阶，不要求每对的两腿分离。设 $l\ll s\ll t\ll R$。本页不比较 $h$ 与 $s,t$。

## 单独选出远端两条边

以下在实际配对中，将从 $Q$ 的正腿接往半径 $O(t)$ 内的两条边合并，优先选 $D$ 的两条。若有 $D$ 的腿没有选到，它的伙伴必在 $H'$，将这些边也合并在此组。选定组有 $j$ 枚 $H'$ 中的正腿接往近处，$j\in\{0,1,2\}$，以及恰 $j$ 枚 $H'$ 负腿接在 $D$ 上。则按[实际配对分组](../stress/ring.md#保留真实配对)，组内费用至多
$$
                 C b_R^2 g_h^j /(\kappa_k\kappa_t).                \tag{1}
$$
$j=0$ 由[双端裂腿界](history.md#结论)。$j=2$ 将两条从 $D$ 出发的边单独成组，用 $C b_h g_h/\kappa_k$，另两条用 $C b_R^2/(\kappa_h\kappa_t)$。$j=1$ 时，记额外远端正负腿为 $v,u$，两个近端为 $a,b$。由[六点交换](interval.md#四个窄团的相对误差)，
$$
 G_{ya} C(D+v-u-a-b)
      \le F(D,a+b)\, C(y+v-u-a)+ F(D,a+u)F(a+b,y+v).
$$
两项分别按 (1) 的右边再乘 $C g_R$ 即可。第二项具体用 $C b_h g_R/\kappa_k$ 和 $C b_R^2/(\kappa_h\kappa_t)$。

因此对 $d=0,1$，从 $H'$ 中删去 $d$ 枚负腿所得的远表 $Q_d$，以及半径 $O(t)$ 内 $3+d$ 枚负腿 $-N$，若这几枚腿到 $x$ 的距离均至少 $cs$，则
$$
        C(Q_d+x-N)
               \lesssim \frac{B_R}{\kappa_t}\,
                             g_s (g_R/g_h)^d .                     \tag{2}
$$
事实上除 (1) 的指定组外，若 $x$ 接往近处，另有 $d$ 条远处到近处的边各付 $C g_R$，$x$ 付 $C g_s$，远处内部剩 $n-j-d$ 对。若 $x$ 接往远处，代价中 $g_s g_h$ 换成 $g_R^2$，上界仍成立。此处 $d=0$ 时的 $x$ 亦可换成同样满足距离条件的任一点。

## 普通中性团

令 $J$ 为 $m$ 对额外普通偶极，腿均在半径 $O(s)$ 内，内部异号相距至少 $c s$。有
$$
       |C(J+Q-T)-C(J)F(Q,T)|
           \lesssim \sqrt{g_t/g_s}\,g_s^m B_R/\kappa_t .             \tag{3}
$$
按[跨组实配对](group.md#中介与两团分离)处理 $\pm J+Q-T$。先选 (1) 的指定组。给 $J,T$ 及 $H'$ 的腿权依次为 $\sqrt{g_s},\sqrt{g_t},\sqrt{g_h}$，$D$ 整对的权为 $b_h/\kappa_k$。指定组费用除以组内权的积至多 $C b_R^2/(b_t b_h)$，若有端点来自 $J$，可再乘 $\sqrt{g_t/g_s}$。其它边均按两腿权乘积上界，凡有 $J$ 的腿跨组也可再乘 $\sqrt{g_t/g_s}$。故两种符号的跨组配对都符合右边。由 Ginibre 及不跨组费用的乘积上界即得 (3)。

## 带窄对的内团

有
$$
 \boxed{\qquad
    |C(P-S+Q-T)-F(P,S)F(Q,T)|
             \lesssim \frac{g_t}{g_s}\,
                           \frac{b_s g_s B_R}{\kappa_l\kappa_t}.
    \qquad}                                                         \tag{4}
$$
先保留一个内偶极。写 $W$ 为 $T$ 的两枚腿及 $H'$ 的全部负腿组成的无号表。则
$$
\begin{split}
  &|G_{xz} C(P-S+Q-T)-F(P,S) C(x-z+Q-T)|\\
  &\hspace{16mm}\le
             \sum_{u\in W} F(P,z+u) C(x-S+Q-T+u).                   \tag{5}
\end{split}
$$
两侧使用[差向开迹](../../switch/identity.md)。第一乘积的差表是 $x'-z'+Q-T$，从 $x'$ 出发，终点是 $z'$ 或 $W$ 中一枚。第二乘积取差 $x'-z'-Q+T$，改从 $z'$ 出发，另一端是 $x'$ 或同一份 $W$ 中一枚。若 $x',z'$ 相连则两乘积的这部分完全相等，其余在各自的方向反转该迹后都由右边控制。保留全部重合标签的编号。

对 $u\in T$，(5) 右边的一项由 (2) 至多为
$$
      C\frac{b_s g_t}{\kappa_l}\frac{B_R g_s}{\kappa_t}.
$$
对 $u$ 源自 $H'$ 的负腿，则是
$$
      C\frac{b_s g_R}{\kappa_l}
                \frac{B_R g_s}{\kappa_t}\frac{g_R}{g_h},
$$
仍用 $g_R^2/g_h\lesssim g_t$。除以 $G_{xz}\asymp g_s$ 符合 (4)。再对 $J=x-z$ 用 (3) 得主项。这里 (3) 的 $\sqrt{g_t/g_s}$ 可以换成 $g_t/g_s$，因中性 $J$ 只要跨组就至少有两枚腿跨出。指定组每多占一枚 $J$ 的腿即多给一次 $\sqrt{g_t/g_s}$，其余各条跨边也各自给一次。

还有同壳上界。当 $s=t$，仍有
$$
          C(P-S+Q-T)\lesssim
                               b_s g_s B_R/(\kappa_l\kappa_s).      \tag{6}
$$
此时 $P,D$ 同号。先用 (1)，不会占用 $P$ 的腿或其伙伴。$P$ 连同两伙伴成组，若两伙伴在近处，付 $C b_s g_s/\kappa_l$。一近一远付 $C b_s g_R/\kappa_l$，两远付 $C b_R^2/(\kappa_l\kappa_h)$。对每个在远处的伙伴，剩余配对还会多出一条从远处到近处的边，另付 $C g_R$，并少一份 $g_h$。因此上界不增。这里 $P$ 的近处伙伴可来自 $S,T$ 中任一对。
