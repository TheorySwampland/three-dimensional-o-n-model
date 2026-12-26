# 给定转角不变资料的任意阶内部 Ward 比较

**定理，研究推导待复核。** 采用[真实角流及确定补偿](compensation.md)的零场自由图、$P_a,W_a,j_e,b_e$。这里不加柱曲率假设。取固定整数 $d$，给定实格函数 $\xi_1,\ldots,\xi_d$，支在 $Q_R$，令
$$
       v_l(e)=\xi_l(e^+)-\xi_l(e^-),\qquad
       \max_{l,e}|v_l(e)|\le C_0/R,\qquad
       v(z)=\sum_{l=1}^d z_l v_l .
$$
$\mathcal G$ 为任意在全部实变换 $\theta\mapsto\theta+\sum_l t_l\xi_l$ 下不变的资料，即它所含的有界测试均逐个保持不变，允许零测集差别。例如可给出所有 $\xi_l=0$ 处的真角，也可在多个分别取常值的区域中给出全部相对角。令 $E$ 表原测度 $\mu$ 下期望，$E_a$ 表 $\mu_a=P_a\,\mu$ 归一化以后的期望。这里 $a$ 是任意给定的实格边表，支在 $Q_R$ 且 $\|a\|_\infty\le C_0/R$。允许 $a=0$。

## 条件指数及任意次数

设 $|F|\le1$ 为任意 Borel 读数，在上述变换下有确定的实荷向量 $q$，即
$$
           F(\theta+\textstyle\sum_l t_l\xi_l)
                         =e^{\mathrm i q\cdot t} F(\theta)
                                  \qquad(t\in\mathbb R^d).
$$
例如 $F$ 为任意整数角字符，$q_l$ 为各点整数荷与 $\xi_l$ 的配对。对一切固定 $A<\infty$、$1\le p<\infty$ 有
$$
  \boxed{\quad
       \left\|\sup_{|z|_\infty\le A}
       \left|e^{-\mathrm i q\cdot z}
                    E_a\left[\frac{W_{a+v(z)}}{P_a} F
                                      \ \middle|\ \mathcal G\right]
                           -E_a[F\mid\mathcal G]\right|
                          \right\|_{L^p(\mu_a)}
                    \le C_{p,A,d} R^{-\epsilon}.
         \quad}                                                      \tag{1}
$$
$z$ 取复数，$\epsilon>0$ 如[能量行列式界](compensation.md#无符号限制的键能量指数矩)，常数与 $q$ 无关。范数按**未归一化**的 $\mu_a$ 取，避免要求 $E P_a$ 有正下界。内层条件期望使用概率归一，不受此常数影响。若 $a=0$ 或 $a$ 本身为有限支撑格函数的梯度，$\mu_a$ 已是概率。缩小或放大盒子的固定倍数只改常数。

具体取 $a=0$，$F=1$，记
$$
             J_l=\sum_e v_l(e)j_e,\qquad
                    V_{lk}=\sum_e b_e v_l(e)v_k(e).
$$
则无条件于任何标度律地有
$$
   \left\|\sup_{|z|_\infty\le A}
       \left|E[e^{z\cdot J-z^\mathsf t Vz/2}\mid\mathcal G]-1\right|
                        \right\|_p\le C_{p,A,d} R^{-\epsilon}.        \tag{2}
$$
这里 $V$ 往往按 $R$ 增大。对一般 $F$，在原点对 $e^{-\mathrm i q\cdot z}$ 和条件对数补偿指数的乘积作任意固定阶导数，非零阶所得 $L^p$ 范数仍为 $O(R^{-\epsilon})$，即[同键减法的部分匹配](wick.md#复相位与重数)中把 $J_l$ 换成 $J_l-\mathrm i q_l$，全词乘 $F$ 后给定 $\mathcal G$。这是原格的条件 Ward 比较。并未要求先把不变资料压缩成磁场读数。

## 实角代换后再延拓

写 $a=a_e,\ v=v(z)_e$，定义下式的逐键系数
$$
   \begin{aligned}
        \alpha_e&=\cos v+(a+v)\sin v-\cos a,\\
        \gamma_e&=(a+v)\cos v-\sin v-\sin a,\\
        H(z,\theta)&=\sum_e
             [J_e\alpha_e C_e+\gamma_e j_e-b_e(a+v)^2/2].
   \end{aligned}
$$
对实参数 $t$，给定 $\mathcal G$ 的积分可在任意 $\mathcal G$ 测试前将 $\theta$ 换成 $\theta+\sum_l t_l\xi_l$。原 Gibbs 因子与 $W_{a+v(t)}$ 相乘，换元后相对于原角密度恰为 $P_a e^{H(t,\theta)}$。因而
$$
        e^{-\mathrm i q\cdot z}
                E_a\left[\frac{W_{a+v(z)}}{P_a}F
                                  \ \middle|\ \mathcal G\right]
                              =E_a[F e^{H(z,\theta)}\mid\mathcal G].
                                                                    \tag{3}
$$
先对实参数成立。对固定格距两边被积式在复参数紧集有确定上界，故条件期望具有全纯版本，可按紧集上的幂级数或正则条件律构造。对实有理参数先取共同满测集，再逐变量延拓即得 (3)。没有对 $F$ 或资料函数假设复角延拓。全格中的换元可先对变换支撑使用 DLR 核。

## 给实背景保留总质量

在 $|z|_\infty\le 2A+1$ 中，
$$
       \alpha_e=(a+v)^2/2+O_A(R^{-4}),\qquad
           \gamma_e=O_A(R^{-3}).
$$
取 $H_0=\Re H$ 或 $\Im H$，对 $|t|\le c R^\epsilon$ 有
$$
                         E[P_a e^{t H_0}]\le C .                    \tag{4}
$$
以实部为例，作配分积分时，原键作用的两个系数除 $J_e$ 后变成
$$
                    (\cos a,\sin a)+t(\Re\alpha_e,\Re\gamma_e).
$$
其长度为 $1+\tfrac12 t\Re[(a+v)^2]+O_A((|t|+t^2)R^{-4})$。虚部有对应公式。去掉全部键相位只增大实配分，剩余的确定补偿正好消去长度变化的一阶主项。累积的常数误差 $O_A((|t|+t^2)/R)$ 有界，对中心化能量用[行列式界 (4)–(5)](compensation.md#无符号限制的键能量指数矩)，得到 (4)。在全格中先取有限自由图用本图 $b_e$，再送自由极限即可。

由于 $E P_a\le1$，(4) 给
$$
             \|e^{H(z,\theta)}-1\|_{L^p(\mu_a)}
                             \le C_{p,A,d} R^{-\epsilon}
$$
对所有固定 $p$ 成立。用 (3) 及条件 Jensen，再以稍大的复参数圆周作 Cauchy 积分，就能把上确界放到范数以内，证明 (1)。

## 任意读数和从不变资料选择参数

对未假设确定荷的 $F$，实参数有
$$
 E_a\left[\frac{W_{a+v(t)}}{P_a}F(\theta)
                              \ \middle|\ \mathcal G\right]
       =E_a[F(\theta+\textstyle\sum_l t_l\xi_l)
                                e^{H(t,\theta)}\mid\mathcal G].
$$
相应等式可直接在条件核上理解。对所有有理参数及角表的一份可数生成代数先固定共同满测集，进而对角表的有界连续测试由实参数连续性延拓到全部参数，最后取测度等式。于是让 $t$ 由 $\mathcal G$ 任意可测地选取、$|t|_\infty\le A$，比较左侧的加权条件角表与右侧不乘 $e^{H}$ 的平移条件角表，二者全变差质量的 $L^p(\mu_a)$ 范数仍至多 $C_{p,A,d} R^{-\epsilon}$。事实上只需在 (4) 的推论中先对 $e^{H}-1$ 本身用 Cauchy 取复参数上确界。这里条件测度可对整张角表使用，资料也可由一组实变换的全部不变事件构成。
