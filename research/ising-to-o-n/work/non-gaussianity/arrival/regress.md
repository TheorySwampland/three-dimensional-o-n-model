# 两枚磁窗有一枚高斯时的一访混合

**研究推导，待复核。** 任意有限零场铁磁球面图序列，$N=2,3,4$，确定的实际半径任意。定义
$$
  X_i=\sqrt2 s_i^1,\quad Y_i=\sqrt2 s_i^2,\quad
  z_i=(X_i+\mathrm iY_i)/\sqrt2,\quad V(f,F)=\langle X_f X_F\rangle ,
$$
其中 $s_i$ 已含半径。对非负窗 $f,F$ 和速率 $v_i\ge0$ 写
$$
   Q=\sum_i v_i z_i^2,\quad
   B(f,F)=\tfrac12\langle Q\,\bar z_f\bar z_F\rangle
                 =\int w\,d\mu_{f,F},\quad w=T(v) .
$$
这里用[普通桥实际时间](../traceaxis/active.md#普通链的绝对时间)，单桥总质量 $V(f,F)$。速率和窗都可以随图改变。

## 结论

若 $V(f,f),V(F,F),\langle |Q|^2\rangle$ 一致有界，且
$$
       B(f,f)\to0,\qquad
       \min_{g\in\{f,F\}}
            \left(V(g,g)^2-\tfrac13\langle X_g^4\rangle\right)\to0 ,
$$
则
$$
                      \boxed{\qquad B(f,F)\longrightarrow0 .\qquad} \tag{1}
$$
特别允许仅 $F$ 高斯。相对[平面图的混合一访](../replica/orthogonal.md#结论)，这里还容许 $N=3,4$，不需要随整张半径表削弱的磁矩单调性。

可取任一共同极限。若有一窗方差趋零，由 Cauchy 和磁矩上界即可。否则固定高斯的那枚窗，除以标准差应用[高斯回归 (1)](gaussian.md#结论)，再恢复单位。以后在极限律上用 $\mathbb E$。对任意固定 $t\in\mathbb R$，
$$
   \frac{\mathbb E[X_F e^{t X_f}]}{\mathbb E e^{tX_f}}
                 =t\,\mathbb E X_F X_f,\qquad
   \operatorname{Var}_{t X_f}(X_F)=\mathbb E X_F^2 .               \tag{2}
$$
当 $F$ 高斯时，$X_f$ 中的独立剩余项在这两个比中消掉。当 $f$ 高斯时，给 $X_f$ 加场不改变 $X_F$ 中的独立剩余项。

## 一次切色

将两个实色放在不同的块 $A,B$，维数各至多二。令 $a_i$ 为 $A$ 块的实际平方振幅，$q_i$ 为总平方半径，$\lambda=\dim A/N$。$X$ 在 $A$，$Y$ 在 $B$。用
$$
     C=\sum_i v_i(a_i-\lambda q_i).
$$
有 $\langle C\rangle=0$，$\langle C^2\rangle\lesssim\langle |Q|^2\rangle$。例如将 $C$ 写成跨块各对平方差之和除以 $N$，每个差用旋转不变性。下文所用的两项切色式在有限图上为
$$
  \begin{aligned}
    \langle C X_F X_f\rangle&=(1-\lambda) B(f,F),\\
    \langle C X_F e^{t X_f}\rangle
                         &\ge t\langle C X_F X_f e^{t Y_f}\rangle
                                    \qquad(t\ge0).
  \end{aligned}                                                       \tag{3}
$$
确实读全部指定磁配对路，固定各条的实色。由[共同染色 (2)](../traceaxis/color.md#一份公共的底层测度)，在余图上平均 $C$，每条 $A$ 色路给出 $(1-\lambda)w$，每条 $B$ 色路给出 $-\lambda w$。余图均值按余量中心化为零。于是首式成立。对次式，比较两边的 $t^{2j+1}$ 系数。左边将 $X_F$ 连至任意一枚 $X_f$，选伙伴的因子 $2j+1$ 抵消阶乘中多出的一项，余下 $2j$ 枚 $X_f$ 在彼此间配对。右边保留同样的 $F,f$ 指定路，只把其余 $j$ 条路全换为 $B$ 色，裸路径权不变，$C$ 的贡献只减不增。所有偶次项为零。有限图上可以求和。这一比较没有将额外的 $j$ 条路当作独立样本。

另需
$$
       \langle C e^{t X_f}\rangle\longrightarrow0,\qquad
       \langle C e^{t Y_f}\rangle\longrightarrow0 .                  \tag{4}
$$
对固定整数 $j\ge1$ 有
$$
        \langle C X_f^{2j}\rangle
            =(1-\lambda)\binom{2j}{2}
               \int w\langle X_f^{2j-2}\rangle_{q-T}\,d\mu_{ff}.
$$
积分以 $w\,d\mu_{ff}$ 计，总质量是 $B(f,f)\to0$。对其余因子用 Cauchy 和条件 Jensen，所需积分只须改成 $4j-4$ 次，恰是同式取 $2j-1$ 的结果除以常数，因 $C$ 的二阶和磁高矩有界而一致有界。$Y$ 同理。用 Cauchy 和固定磁指数矩截断级数即得 (4)。

## 一次联合的振幅比较

给定全部 $a$，置
$$
   L=\mathbb E[X_F X_f\mid a],\qquad
   J=\mathbb E[e^{tY_f}\mid a],\qquad
   I=\mathbb E[e^{tX_f}\mid a].
$$
沿用图上的原概率。由[两块振幅](../amplitude/tilt.md)，$L,C,I$ 递增，$J$ 递减，振幅有 FKG。$L,I,J$ 固定 $t$ 时的各阶矩一致有界。由 (4) 有 $\operatorname{Cov}(C,I),\operatorname{Cov}(C,J)\to0$。还有
$$
                          \operatorname{Cov}(L,J)\to0.              \tag{5}
$$
事实上两块角度条件独立，故 $\langle LJ\rangle=\langle X_F X_f e^{tY_f}\rangle$。当 $t>0$，同时旋转 $X,Y$ 得
$$
             \langle X_F X_f e^{tY_f}\rangle
                         =t^{-1}\langle Y_F e^{tY_f}\rangle.
$$
于是 (2) 正好给出 (5)。

关键是既保留 $C$ 又保留 $L$。任取在两个变量上分别有一致有界斜率的有界函数 $\phi$，设两斜率界为 $c_1,c_2$。将 $c_1 C+c_2L\pm\phi(C,L)$ 与 $J$ 作反向比较，得
$$
      |\operatorname{Cov}(\phi(C,L),J)|
          \le c_1|\operatorname{Cov}(C,J)|+c_2|\operatorname{Cov}(L,J)|.
$$
截断两坐标再相乘，先取图列极限，再用 $C$ 的二阶界及 $L,J$ 的高矩去掉截断。因此
$$
         \langle C X_F X_f e^{tY_f}\rangle
             =\langle CLJ\rangle
             = (1-\lambda)B(f,F)\langle e^{tY_f}\rangle+o_t(1).    \tag{6}
$$
同样仅用 $C$ 和 $I$ 的同向比较，给任意固定 $A>0$ 有
$$
             \operatorname{Cov}(\min(C^2,A),I)\to0 .
$$
故取共同极限，在加 $tX_f$ 的极限律下，$C$ 的均值为零且二阶矩至多原来的统一上界。这一步用有界截断后单调收敛，不需要格点上 $C$ 的高阶矩。含 $C$ 一次的乘积可直接取限，因为其余因子有任意固定阶矩。

设 $B(f,F)$ 沿该子列趋于 $b$。以 $\langle e^{tX_f}\rangle$ 除 (3) 次行，使用 (6) 及两份配分相等，得
$$
       (1-\lambda)t b\le
           \operatorname{Cov}_{t X_f}(C,X_F)
                       \le C_0\sqrt{\mathbb E X_F^2}.
$$
最后一步用 (2)，常数与 $t$ 无关。对每个固定正整数 $t$ 都成立，所以 $b=0$。这证明 (1)。

## 一次更新不会把一访消掉

设 $F$ 方差为一且第四亏损趋零，$\langle |Q|^2\rangle\le K$，$B(F,F)\ge b>0$。取[一访映射](../slow/circuit.md#非线性映射)
$$
         g_i=\frac{v_i\langle z_i^2\bar z_F^2\rangle}{2V(i,F)}
$$
并在零分母处取零。该页的 (1) 至 (3) 给出
$$
       b^2\le V(g,F)^2\le V(g,g)\le C_K,\qquad
                          2B(g,F)\ge V(g,g) .
$$
所以由 (1)，存在仅依赖 $K,b,N$ 的正数 $c$ 及第四亏损门槛 $\epsilon>0$，使该亏损小于 $\epsilon$ 时 $B(g,g)\ge c$。这不要求 $g$ 的高度受 $F$ 控制，也不要求 $g$ 的亏损小。没有由此得到任意次更新的统一下界。
