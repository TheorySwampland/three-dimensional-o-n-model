# 保球轨道的似然波动、误判和相位赔率有同一系数

**伸缩不动磁聚点上的研究推导，待复核。** 取非零物理荷 $\chi$ 的正单位底态 $v$、底能 $d$。在[单位双曲球](../fixed/weight.md#积分与保测变换)内记
$$
        V_z=(1-|z|^2)^d e^{z\cdot P}v,\qquad
        \mu_z=V_z^2 q .
$$
对双曲距离为 $L$ 的 $z,w$，令
$$
     k_L=\langle V_z,V_w\rangle=\cosh^{-2d}(L/2),\qquad
     d\Sigma=\frac{V_z V_w}{k_L}\,dq,\qquad Z=\log(V_z/V_w).
$$
保球酉为保正的带权复合作用，故同时移动两点不改变 $Z$ 的分布。

## 结论

存在常数 $\sigma_\chi\ge0$，使
$$
        \boxed{\quad
            Z/\sqrt L\ \Longrightarrow\ \mathcal N(0,\sigma_\chi^2),
           \qquad
            \big|\|Z\|_{L^2(\Sigma)}-\sigma_\chi\sqrt L\big|\le C
                          \quad(L\ge1).
              \quad}                                              \tag{1}
$$
对每个固定 $p<\infty$，分布收敛伴有 $p$ 阶绝对矩收敛。这个系数就是[完整相位赔率](odds.md#结论)的 $\varsigma/\sqrt a$，$a=|\log\rho|$。因而和所选单元、相位实现都无关。若 $\sigma_\chi=0$，则 $Z$ 在所有固定有限阶矩中一致有界。

对整个真实角图上的两点区分，有
$$
       \boxed{\quad
       \frac{\int\min(d\mu_z,d\mu_w)}{k_L}
          =E_\Sigma e^{-|Z|}
          \ \begin{cases}
               \asymp 1,&\sigma_\chi=0,\\
               \in[c/\sqrt L,\ C(\log(2+L))^2/\sqrt L],
                                                 &\sigma_\chi>0 .
           \end{cases}
            \quad}                                                \tag{2}
$$
故在全角图中，即使观察全部物理角，也不会比给定一段完整相位表多损失任一固定正幂的双曲长度。这些结论只用本荷，不要求它满足更低荷的排除。

## 赔率的有限高矩

先补充[赔率的四阶界](odds.md#四阶及分布极限)。在平稳律 $\nu$ 中对每个固定 $p\ge1$，
$$
                      \|Y_n\|_p\le C_p (1+\varsigma\sqrt n).
                                                                    \tag{3}
$$
对于正方差，用该处的同一分段法归纳到各个偶阶 $p$。把两段间隔取 $C_p'\log(2+n)$。所有混合项的独立化误差由任意阶粗界 $O_p(n)$ 和最大相关给出至多常数。中间各项中 $Y_m$ 或 $Y_l$ 的一次均值为零，余下各自最高幂至多 $p-2$，归纳后总计 $O_p(n^{p/2})$。两个纯项的归纳系数和为 $2^{1-p/2}+o(1)<1$，缺陷及空白只另付 $O_p(\log n)$ 范数，故可闭合。

零方差时事实上有共同的 $C e^{-c\sqrt t}$ 尾。令 $P(t)=\sup_n\nu(|Y_n|>t)$，已知 $P(t)\le C/t^2$。固定大的 $t$，以 $g=\lceil\sqrt t\rceil$ 层空白分开两个长度为 $n$ 的段，记两段量为 $U,V$。由最大相关，
$$
        \Pr\{|U|>t,\ |V|>\sqrt t\}
          \le\Pr\{|U|>t\}P(\sqrt t)+C e^{-c\sqrt t}.
$$
两段对调也一样。故以至少
$2\Pr\{|Y_n|>t\}(1-P(\sqrt t))-C e^{-c\sqrt t}$
的概率，一段模超过 $t$，另一段不超过 $\sqrt t$。以至多 $C e^{-c\sqrt t}$ 的例外概率，两次拼接缺陷和中间段本身之和的模不超过 $C_0\sqrt t$，用[缺陷尾 (1)](joinphase.md#结论)和[空白段的粗尾](odds.md#正方差时的小区间)。因此对 $n$ 取上确界有
$$
                P(t)\le \tfrac23 P(t-C_1\sqrt t)
                                       +C e^{-c\sqrt t}
$$
在充分大 $t$ 成立。迭代 $\lfloor c_1\sqrt t\rfloor$ 次，$c_1$ 充分小，始终在 $[t/2,t]$ 内，即得所述尾及 (3)。

## 转到异侧正底对

取 $L=an-2\log l$，$l$ 在 $(0,1/4)$ 的一个固定紧子区间内。所有充分大的 $L$ 均可如此选。按保球群在等距点对上的传递性，取[异侧两点](phasecap.md#结论)的 $s=l\rho^n,S=1/l$ 即可。此时 $Z$ 与[全角赔率](angleodds.md#结论)的记法一致。相应的常数对上述 $l$ 共同，因为两端在单位球内的相对位置都在紧内集。[式 (1)](angleodds.md#结论)给 $Z-Y_n$ 的一致指数尾。以 $\sigma_n^+$ 表 $\Sigma$ 投到扩张表的律；它对 $\nu_n$ 有统一 $1+\epsilon$ 阶矩。故 (3) 及 $Z$ 的相同估计在这一换律后仍成立，可用更高阶再作 Hölder。

$\sigma_n^+$ 在两端各去 $j$ 层后的边缘与 $\nu_{n-2j}$ 的总变差至多 $C e^{-a\eta j}$。由[两端的径向向量 (4)](phasecap.md#径向两端的正密度)，把两份归一热步换成底投影即得。取 $j=\lfloor\log(2+n)\rfloor$，删前后 $Y_n$ 之差在二阶至多 $C(1+\sqrt j)$，由 (3) 和两次拼接缺陷，再换到 $\sigma_n^+$。故[完整环中心极限](odds.md#结论)给 (1) 的分布极限，所有固定矩由高阶界传递。

为使范数误差有界，以 $Y^{(j)}$ 表去掉两端各 $j$ 层后的赔率，空表置零。逐次望远镜展开其平方。在 $\nu_n$ 下每个固定阶 $p$ 有
$$
      \|(Y^{(j)})^2-(Y^{(j+1)})^2\|_p
                             \le C_p(1+\sqrt n),
$$
由 (3) 和单步差即可。比较两律在这份差上的期望，只看删 $j$ 层后的边缘。它们的密度差在一阶为 $O(e^{-a\eta j})$，在 $1+\epsilon$ 阶一致有界，故在某个 $1+\epsilon'$ 阶有指数衰减。逐项以 Hölder 求和得
$$
               |E_{\sigma_n^+}Y_n^2-E_{\nu_n}Y_n^2|
                                                \le C(1+\sqrt n).
$$
最后一层或两层的余项同样有界。当 $\varsigma>0$，两范数之和至少为 $c\sqrt n$，故差有界。$\varsigma=0$ 已由 (3) 有界。再用 (1) 所引的全角换律及 $L=an+O(1)$，得到 $\sigma_\chi=\varsigma/\sqrt a$ 及第一组结论。

## 全角的误判

若 $\sigma_\chi=0$，(1) 的二阶界和 Jensen 给 (2)。若 $\sigma_\chi>0$，去掉两端各 $j=\lceil C_1\log(2+n)\rceil$ 层。$Z-Y^{(j)}$ 的模超过 $C_2\log(2+n)$ 的概率至多 $O(n^{-2})$。确实先用[全角差的指数尾](angleodds.md#结论)，再在 $\nu$ 下用两次拼接缺陷及长度 $j$ 的粗指数尾，按 $\sigma_n^+$ 的固定密度矩传递。两个常数依次取大。中间段在 $\Sigma$ 下距平稳律的变差也为 $O(n^{-2})$，故用[小区间 (2)](odds.md#正方差时的小区间)得 (2) 上界。

下界仍按[两段的相反赔率匹配](bayesphase.md#匹配两段的相反区间)取 $n=2m+g_0$，$g_0$ 为相邻两个足够大的固定数之一。允许将 $l$ 的固定紧区间事先选得充分靠近零。于是 $\sigma_n^+$ 在该文 (7) 中直接充当下界测度。具体地，在[式 (4)](phasecap.md#径向两端的正密度)中把端点 $v_z,v_{w_+}$ 都取到足够接近 $v$，它们在 $v$ 上的投影本来就是一。由[两段的矩形好集 (5)](joinphase.md#分离两段的上盖)，在匹配事件 $A$ 上有
$$
             \Sigma(A)\ge c J,\qquad
             J=(\nu_m\otimes\nu_m)(A)\ge c'/\sqrt m .
$$
$A$ 在两头各自的好集 $G_m$ 中，并有
$|Y_m^{(1)}+Y_m^{(2)}|\le1$。在选取两段好集时再由[更换一个端点后的矩形估计 (7)](adaptivephase.md#补回空白及近端的小事件)，加上下列两份要求：
$$
     (\mu_s^{A_n})_{m|m}\le C\bar p_m\otimes\bar p_m,\qquad
     (\mu_S^{A_n})_{m|m}\le C p_m\otimes p_m .
$$
理由是[两端各自的真空式 (3)](angleodds.md#两端分别只换一个真空向量)只在相应一侧换成范数一致有界的一根向量，先在自然锥中取正部即可。单段好集上另有 $Q_m\le C\nu_m$。

写 $Y_*=Y_m^{(1)}+Y_m^{(2)}$。在 $A$ 上，
$$
 \begin{aligned}
       \int_A e^{Z-Y_*}d\Sigma
          &= k_L^{-1}\int_A e^{-Y_*}d\mu_s
             \le C k_L^{-1} e^{-2amd}
                          (Q_m\otimes Q_m)(A)
             \le C'J .
 \end{aligned}
$$
最后一步用 $k_L\asymp e^{-and}$ 和 $g_0$ 有界。换号同理。因此有固定 $C_*$ 使
$\Sigma(A,|Z|\le C_*)\ge c J/2$，得到 (2) 下界。在有界的 $1\le L\le L_0$ 范围，[角密度的紧集矩](anglecost.md#结论)给两个估计所需的共同常数。
