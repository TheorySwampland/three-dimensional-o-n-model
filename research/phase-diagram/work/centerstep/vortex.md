# 无磁化点的单面元环流有可和的四次距离矩

**研究推导，待复核。** 三维最近邻铁磁单位球面，任意固定有限 $N\ge4$，$\beta>0$，$m_*(\beta)=0$。在零场偶周期热力学极限 $\pi$ 上，使用[法向电流谱](current.md)的 $j,K,F$。该文的 (5)、(6) 两式只需坐标反射、无散度及[格点谱锥](../erosion/cone.md)，因此同样用于 $N=4$。以第一轴为时间，写
$$
       \Omega(x)=j_3(x+e_2)-j_3(x)-j_2(x+e_3)+j_2(x).
$$
这是一个格点小正方形上的角流环和。下式不要求中心异常，也不需磁场极限取 Wick 值。

## 结论

有
$$
    \boxed{\qquad
          C_R=\pi\big(\Omega(0)\Omega(R e_1)\big)\ge0,\qquad
                       \sum_{R=1}^\infty R^4 C_R<\infty.
          \qquad}                                                   \tag{1}
$$
各 $C_R$ 是正转移的同一向量矩，因而还有 $R^5 C_R\to0$。这把[自由盒中心异常所需的轴向读数](current.md#结论)中的法向边和切向环流分开。沿自由盒中心异常的子列，略去 $o(\log L)$ 个二进尺度后，有
$$
           \frac{R^2 C_R}{K_{11}(R e_1)}\longrightarrow0
                   \qquad(2\le R\le L^{a_0},\ R=2^i).
                                                                    \tag{2}
$$
事实上按 (1)，在 $i\le a_0\log_2 L$ 内除了 $o(\log L)$ 项，有 $(\log L)2^{5i} C_{2^i}\to0$。先丢弃 $i\le\sqrt{\log L}$，再用尾和开方作阈值即可。分母用[单尺度下界 (4)](current.md#结论)。这里的核都是无限格的普通平移不变态读数。

## 横向谱的振幅

写 $k=(w,u)$，$u=(u_2,u_3)$，$v_i=2\sin(k_i/2)$，$v_\perp=(v_2,v_3)$，$e=(-v_3,v_2)/|v_\perp|$。当 $u\ne0$ 时置
$$
      A(w,u)= e^{\mathsf T}\widehat K_{\perp\perp}(w,u)e .
$$
它关于 $|w|\in[0,\pi]$ 不减，因真实切向流的协方差是 Poisson 核的非负混合，接触项为常数。对 $a>0$ 充分小、$H\ge4$ 且 $H^2 a\le1$，在 $a/2\le |u|\le a$ 上一致有
$$
  \boxed{\quad
       0\le A(a,u)-A(0,u)
           \le C\left[F(2Ha)-F(a/H)+(a^2+H^{-2})F(2Ha)\right].
        \quad}                                                       \tag{3}
$$

先比较轴频和对角频。记 $F^0(q)=\widehat K_{11}(0,q,0)$。对 $0<q\le1$ 有
$$
            0\le F(q)-F^0(q)
                   \le C[F(2q)-F(q)].                              \tag{4}
$$
把第三轴当时间。在固定其余频率 $(0,q)$ 时，实角流是切向读数。Poisson 核沿第三轴的谱参数 $\lambda$ 满足 $1-\lambda\ge c q$，由[全联合谱下界](../erosion/cone.md#转移能量和格点动量的显式下界)。以 $h(t)=4\sin^2(t/2)$ 记
$$
     P_\lambda(t)=
        \frac{1-\lambda^2}{(1-\lambda)^2+\lambda h(t)}.
$$
则 $P_\lambda(0)-P_\lambda(q)\le C[P_\lambda(q)-P_\lambda(2q)]$，因 $h(q)/(h(2q)-h(q))$ 和 $\lambda h(2q)/(1-\lambda)^2$ 有界，$\lambda=0$ 时两项均为零。对谱积分后用另一个横动量的单调性即得 (4)。

记 $E=F(2Ha)-F(a/H)$。在 $a/H\le q\le a$ 有 $F^0(q)\ge F(2Ha)-C E$。由[法向表示 (6)](current.md#法向边的谱表示)，若法向频率为 $p$，两个横向频率组成 $z$，$|p|,|z|\le a$ 且 $z\ne0$，则该方向的对角元至少为
$$
          (1-Ca^2)\frac{|z|^2}{p^2+|z|^2}\, F^0(\|z\|_\infty).
                                                                    \tag{5}
$$
用到 $D(\lambda)\ge |z|^2-O(|z|^4)$，二次项前的系数为一。$A(0,u)$ 恰是两个切向对角元之和，因为无散度使 $v_\perp$ 落在该块的核内。把 (5) 用于两项，它们的两个分式相加为一。若一项横动量小于 $a/H$，可直接删去，所少的分式不超过 $4/H^2$。故
$$
                A(0,u)\ge F(2Ha)-C E-C(a^2+H^{-2})F(2Ha).
$$

另一方面，无散度还给出
$$
       A(w,u)=\widehat K_{22}(w,u)+\widehat K_{33}(w,u)
                        -\frac{v_1^2}{|v_\perp|^2}\widehat K_{11}(w,u).
$$
取 $w=Ha$。前两项至多 $2F(2Ha)$。用法向表示直接估计最后一项，注意
$$
   \frac{h(w)}{|v_\perp|^2}\cos^2(w/2)
        \frac{D(\lambda)}{D(\lambda)+h(w)}
                 \ge 1-C(H^{-2}+(Ha)^2).
$$
由 $H^2a\le1$ 得 $(Ha)^2\le H^{-2}$。由于 $\|u\|_\infty\ge a/(2\sqrt2)$，待扣项至少为 $F(2Ha)-C E-C H^{-2} F(2Ha)$。由 $A(a,u)\le A(Ha,u)$ 便得 (3)。

## 四次矩的求和

对固定 $u\ne0$，以 $\omega_u$ 表示真实切向流在方向 $e$ 的时间谱测度，支在 $1-\lambda\ge c|u|$。由 $\Omega$ 的格差符号及时间反射，
$$
    C_R=\int |v_\perp|^2\int \lambda^R\,d\omega_u(\lambda)
                                \frac{du}{(2\pi)^2},\qquad
    A(a,u)-A(0,u)=\int [P_\lambda(0)-P_\lambda(a)]\,d\omega_u .
$$
在 $a/2\le |u|\le a$ 及此支撑上，
$$
      \sum_{R\ge1} R^4\lambda^R
        \le \frac{C\lambda}{(1-\lambda)^5}
        \le C a^{-4}\,[P_\lambda(0)-P_\lambda(a)].
$$
确实右边方括号至少为 $c\lambda a^2/(1-\lambda)^3$，给出结果。环带横频面积及 $|v_\perp|^2$ 各给 $O(a^2)$，因此只需证明 (3) 右边在二进 $a$ 上可和。远离零的其余频率由谱隙及真实切向协方差的算子界直接可和。

取 $a=2^{-j}$、$H=\sqrt j$，略去有限项后满足 $H^2 a\le1$。由[零磁化点的对数幂](../../../ising-to-o-n/work/uniform-phase-diagram/center/decay.md#结论)，存在 $\nu>0$ 使 $F(2^{-j})\le C j^{-\nu}$。故 $(a^2+H^{-2})F(2Ha)$ 可和。把 $E$ 用非负差
$$
                 d_k=F(2^{-k})-F(2^{-k-1})
$$
作望远镜求和，每个 $d_k$ 至多出现 $C\log(2+k)$ 次。由分部求和，$\sum_k d_k\log(2+k)<\infty$。这证明了 (1)。同一证明在 $R^4$ 后还可乘 $\log^\gamma(2+R)$，$0<\gamma<\nu$。确实时间求和多付 $C_\gamma\log^\gamma(2/(1-\lambda))\le C'_\gamma (1+j)^\gamma$，再对 $d_k$ 用权 $(1+k)^\gamma\log(2+k)$ 作分部求和即可。

本页仍未把法向边的 $R^3 K_{11}(R e_1)$ 以固定常数压到 $R^5 C_R$。沿异常序列，两者若有这样的比较就会与 (2) 冲突。

对 $N\ge5$，由[角增压迭代 (1)](move.md)及[正交平面上界 (1)](../../../ising-to-o-n/work/continuity/smooth-charge.md#结论)取 $k=t,\eta=\sqrt t$，这里的 $\nu$ 可取任意
$$
           0<\nu<\frac{\log\lfloor N/2\rfloor}{\log(2/B_*)},
             \qquad B_*>0.50482 .
$$
从而 (2) 的分子还可以乘 $\log^\gamma(2+R)$，对任意固定的 $0<\gamma<\nu$ 成立。另一方面，若 $5\le N\le7$，在[单半径比较 (1)](current.md#结论)中取
$$
       H=C_0\left(\log L/\log^\nu(2+R)\right)^{1/2}
$$
且 $C_0$ 充分大，由 (8) 处的同一吸收给出
$$
   R^3 b_R^2\ge c R^3 K_{11}(R e_1)\ge
                c'\frac{\log^{3\nu/2}(2+R)}{(\log L)^{5/2}},
                   \qquad 2\le R\le L^{a_0}.
$$
这条下界没有例外尺度。
