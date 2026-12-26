# 非高斯尺度出现次数控制任意强度的增压

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。把[双层横核导数的相对折扣](../coboundary/differential.md#传回相对折扣)用于[随根细分](../arm/power.md#随根细分)。无需全格距极限，也无需一条格点历史上每一级都有二点幂次。实际代价随遇到非高斯尺度的次数相乘。

## 真实格距的估计

用单分量 $G(x,y)=\mathbb E s_x^1 s_y^1$，$X_R=\sum_{|x|_\infty\le R}G(0,x)$，$a_R^2=X_R/R^3$。取边长 $R=2^j$ 的格点立方体 $C$（每边恰 $R$ 个点），$f_C$ 为均匀概率，写
$$
       F_C=\sum_x f_C(x)s_x^1/a_R,\qquad
       K_h(x,y)=\langle s_x^2s_y^2\rangle_h,\quad
       m_h(x)=\langle s_x^1\rangle_h
$$
其中非负纵场按指数 $\sum h_xs_x^1$ 计。记 $d_i$ 为[半径 $2^i$ 上的四点亏损](../../non-gaussianity/selection/density.md)。给任何固定 $\epsilon>0$，设
$$
 N_j(m)=\#\big\{i\in[j-m,j]\cap[1,j]:d_i\ge\epsilon\big\},\qquad
 m(t)=\min\{j,\lfloor\log_2(2+t)/3\rfloor\}.
$$
有常数 $c,C_0>0$，使任意 $y$ 及 $t\ge0$ 满足
$$
 \boxed{\qquad
      h\ge(t/a_R)f_C\quad\Longrightarrow\quad
      K_h(f_C,y)\le C_0 e^{-c N_j(m(t))}G(f_C,y).
 \qquad}                                                           \tag{1}
$$
可先取有限支撑的外场，再按横核的单调性扩大。$C_0,c$ 可依赖 $\epsilon$，与 $j$、位置和外场总量无关。

特别地，在[以所选根结尾的每个区间都有正比例非高斯尺度](../../non-gaussianity/selection/anchor.md#同时向两边计数)的集合 $\mathcal A$ 上，有 $\omega,\eta>0$，
$$
 \begin{aligned}
   K_h(f_C,y)&\le C_0(1+\min(t,R^3))^{-\omega}G(f_C,y)
                                   &&(h\ge(t/a_R)f_C),\\
   \log \mathbb E e^{t F_C} &\le C_0 \min(t^2,|t|^{2-\omega})
                                   &&(t\in\mathbb R),\\
   \|F_C\|_p&\le C_0 p^{1/2-\eta}
                                   &&(p\ge2).
 \end{aligned}                                                       \tag{2}
$$
这批格点半径有正下对数密度，并可保留[非高斯双向复返和严格指数](../../non-gaussianity/recurrence/strict.md)。最后两行还适用于系数的向量长度逐点不超过 $C_1f_C/a_R$ 的任意实磁窗，常数可依赖 $C_1$。

## 每个可用尺度的输入

设 $s=2^i$，$d_i\ge\epsilon$，$D$ 是边长 $s$ 的任意格点立方体。先说明在振幅 $b_s=c_*/a_s$ 下，$f_D$ 满足[相对折扣 (6)](../coboundary/differential.md#传回相对折扣)的全部零场假设。只需所有充分大的这种 $i$。

* 对 $x\in D$ 有 $G(x,f_D)\le a_s^2$。取 $c_*>0$ 小，振幅改变后的行和有严格余量。
* 由[单步增长 (2)](../../non-gaussianity/selection/anchor.md#两个单步增量)，$X_s-X_{s/2}\ge c X_s$。于是轴向 $g(s/2)\ge c a_s^2$。再用[位置比较和轴向对数凸](../../infrared/scale.md)，$g(s/4)\le C a_s^2$，故 $g(3s)\ge c'a_s^2$，支撑内最小二点也有此下界。
* 由[固定测试的下界 (2)](../../non-gaussianity/selection/density.md#结论)，取一个非零非负光滑窗，平移后严格支在边长 $s$ 的 $D$ 内，系数由 $C f_D$ 逐点控制。其方差至少为 $c a_s^2$。同色四点 Wick 亏损逐项非负，故 $-\kappa_4(\sum_x b_s f_D(x)s_x^1)$ 有共同严格正下界。

由此存在 $e_*,\lambda,\delta>0$，对上述全部立方体及任一背景 $H\ge0$ 有
$$
   \max_{x\in D}m_H(x)\le e_* a_s
   \quad\Longrightarrow\quad
        K_{H+w_D}(f_D,y)\le(1-\delta)K_H(f_D,y),
                 \qquad w_D=\lambda f_D/a_s .                       \tag{3}
$$
这里已还原到单位圆并将 $c_*$ 吸收进常数。同一式用于真全格的意义是每组固定的 $f_D,H$ 先取足够大自由盒，保留前提的余量，再作自由耗尽。

## 只在选中的层级加场

[滑动红外 (1)](../../infrared/scale.md#结论与临界点)给
$$
                 a_u/a_s\le C(s/u)^{1/2}\qquad(s\le u).               \tag{4}
$$
取一个足够大的固定整数 $J$。在 $[j-m,j]$ 内的可用指标中由大到小选取，每选一个跳过其后 $J-1$ 个整数。扣去固定的起始阈值后，选取次数 $k\ge N_j(m)/J-C$。把 $C$ 二进细分到这些层级，相邻选取层级的间距不必有上界。

对每个 $x\in C$，在包含 $x$ 的单支上由大到小加 $w_D$。当边长 $s$ 的方块 $D$ 准备加场时，旧场 $H_D$ 只包括已选的严格祖先 $A$。由 Ward 公式 $m_H=K_H H$ 及 $K_H\le G$，
$$
    \max_{x\in D}m_{H_D}(x)\le C\lambda\sum_{A\supsetneq D}a_{s(A)}
         \le C'\lambda\, a_s\sum_{l\ge1}2^{-lJ/2}\le e_*a_s .
$$
最后固定 $J$，故 (3) 可用。每个选取层级在所有子块上以 $|D|/|C|$ 加权。其旧场在同一个选取母块内相同，所以加场后的加权横核至多为上一个层级加场后加权横核的 $1-\delta$ 倍。第一层旧场为零，故最后得到
$$
    \sum_{x\in C} f_C(x) K_{\sum_{D\ni x}w_D}(x,y)
                          \le(1-\delta)^k G(f_C,y).                 \tag{5}
$$
每条单支的场逐点至多 $C 2^{3m} f_C/a_R$，由均匀概率和 (4) 直接按层求和。因而只须将 $m(t)$ 减小一个固定常数，给定 $h$ 就同时压过每份单支场。由横向核的正场单调性，(5) 给 (1)，跳过的固定层数由 $C_0$ 吸收。$t$ 有界时直接用 $K_h\le G$。

## 从折扣到任意阶

$j\in\mathcal A$ 时 $N_j(m)\ge c_1 m-C$，所以得到 (2) 首行。令 $P(t)=\log\mathbb E e^{tF_C}$。对 $t>0$ 有
$$
            P'(t)=t K_{t f_C/a_R}(f_C,f_C)/a_R^2 .
$$
积分至 $R^3$ 用首行及 $G(f_C,f_C)\le a_R^2$。更大参数用 $|F_C|\le1/a_R\le C R^{3/2}$，缩小 $\omega$ 到小于 $1/2$ 即得第二行。负参数由反号对称。指数 Markov 优化给出第三行，可取 $\eta=\omega/(2(2-\omega))$。向量窗按磁腿的无向配对展开，每条开迹两端的内积由向量长度之积控制，故所有偶矩和指数均由对齐后的第一分量窗控制。

(2) 还给出同尺度的连续磁窗矩界。若要在同一条趋于无穷的格点列上同时使用许多缩小尺度，可以将 $\mathcal A$ 的指示也记录在[复返表](../../non-gaussianity/selection/power.md#还可保留格点的两侧估计)中。选在该指示为一的典型根，任一固定回返位置的指示最终在原格上也是一。因此对所有这些位置，先取格距极限，(2) 的常数完全相同。此处没有推断每个二进位置都满足首行的同一折扣。
