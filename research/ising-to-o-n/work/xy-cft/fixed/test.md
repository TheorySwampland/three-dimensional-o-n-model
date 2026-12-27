# 一只固定小盒检验整个物理荷的真空振幅

**研究推导，待复核。** 接[真实平面上的单侧振幅 (1)–(8)](../pulse/lower.md)，使用该处的实际原格、极限次序及 $t$。三维最近邻自由 XY 在 $\beta_\chi$ 的极限磁场 $P$ 伸缩不动。允许在到达 $P$ 前经过其它尚未不动的场，需要[两份中心分位数 (1)](../pulse/cube.md#结论)和该页指定的共同正制备。**本页只把反向不等式化为一个固定几何的检验，未给出该不等式。**

用 $\Pi$ 表真实时间零面，$p_\Pi$ 为其真律，每格概率坐标中的真空为一。取[下半空间正标记](../pulse/lower.md)所到达的非平凡物理荷 $\beta$，$d_\beta=3$，在[两孔图](part.md#哪些乘子能保持物理时间)上有 $\mathcal K_\beta=L^2(T_\beta,q)$。记 $v=v_\beta$ 为单位正底态，$W=W_\beta$ 为[保球权 (1)](weight.md#积分与保测变换)。设 $B$ 为欧氏三维单位球，$\kappa=|B|$。在严格负时间半空间取有正体积的任一紧长方盒 $A$，记
$$
    W_A=\kappa^{-1}\int_A\psi_z\,d^3 z
        =\kappa^{-1}\int_{g(A)} e^{z\cdot P_{\rm rad}}v\,d^3 z,
      \qquad d_A=W_A/W .                                             \tag{1}
$$
$g$ 为[半空间到球的换图 (2)](../pulse/orthant.md#半空间映到球内)，对负时间先取绝对值。$P_{\rm rad}$ 是球图升算子。$W_A$ 属于 $\mathcal K_\beta$ 且严格正，$0<d_A<1$ 几乎处处。当 $A$ 递增穷竭半空间，$d_A\uparrow1$。下文 $[\,\cdot\,]$ 表规定的超积，$\lim$ 表相应极限，向量皆按强代表读。

## 只用一份正向量

令 $H=\sqrt{vW}$。这是严格正单位向量，因为 $\int vW\,dq=1$。取面上任一非负代表 $h$ 满足 $[h]=H$。另取任一面读数 $0\le a_A\le t$，满足 $[a_A]=W_A$。后者由前引单侧振幅上界把任一非负代表截到 $t$ 即可。记 $M_A=a_A/t$。可用下节的真实壁事件读取 $M_A$。

有
$$
              \boxed{\qquad
         \lim E_{p_\Pi}[h^2 M_A]\ \le\,
                        |g(A)|/\kappa .
                      \qquad}                                      \tag{2}
$$
任意预先选定的一只 $A$ 上取等，等价于对**每个** $f\in\mathcal K_\beta$ 的非负向量，每个非负强代表 $f'$ 和每个 $c>0$，
$$
                  \boxed{\qquad
            [f'\wedge ct]= f\wedge cW .
                    \qquad}                                        \tag{3}
$$
右端为两孔图中的逐点截幅。这一结论在[各行也不动](ratio.md#共同尺度及其归一)时用另一条论证得到了相应的归一。本页的 $t$ 始终按原格正标记的中位数与大盒平均定标，未将两个来源的数值预先认同。

更精确地，有一份不依赖 $A$ 的角函数 $0\le b\le1$ 在 $T_\beta$ 上，使对任意强代表 $f'$，$[f']=f\in\mathcal K_\beta$，有
$$
       \lim E_{p_\Pi}[|f'|^2 M_A]
                     =\int_{T_\beta}|f|^2 b d_A\,dq .               \tag{4}
$$
各代表允许随所用全部指标变化。$b$ 是压到物理空间后的函数。不能直接把 $[M_A]$ 作为算子强极限等同于 $b d_A$。

## 按原格事件读取

按[互斥小盒 (4)–(7)](../pulse/lower.md#互斥误差在整面二阶范数中仍小)在 $A$ 放半宽 $s$ 的小盒，网距 $2(1+\delta)s$。$F_j$ 是每个小盒内相对宽度 $\theta<1$ 的正标记平均在该壁的预测，所用归一为 $T=\kappa t/8$。取
$$
       D_j=\{(1-\epsilon)T\le F_j\le (1+\epsilon)T\},\qquad
       D_A=\bigcup_j D_j,\qquad 0<\epsilon<1/2 .
$$
在给定 $A$ 上，依次取规定的原格极限、$s\downarrow0,\delta\downarrow0,\theta\uparrow1,\epsilon\downarrow0$ 后，有
$$
                [\,t\,\Pr(D_A\mid\Pi)\,]=W_A .                      \tag{5}
$$
确实所引 (5) 对新的 $D_j$ 不变，只须用[两侧相对误差的集中 (2)](../pulse/cube.md#结论)控制坏质量。$T\to\infty$，故互斥误差 (6) 也不变。于是
$$
          \left[E\left[\sum_j F_j\mathbf1_{D_j}
                                 \,\middle|\,\Pi\right]\right]
                    \ \longrightarrow\ \frac18\int_A\psi_z\,d^3z
$$
在二阶范数中成立。对固定 $\epsilon$，重叠处的 $T$ 可用 $F_j/(1-\epsilon)$ 上盖，故 $T\sum_j\mathbf1_{D_j}$ 与 $T\mathbf1_{D_A}$ 在面预测上只有趋零的二阶误差。将 $F_j$ 换成 $T$ 至多损失 $\epsilon/(1-\epsilon)$ 乘前式左端的二阶范数。最后乘 $8/\kappa$ 便得 (5)。新增外层极限可全用自由超滤，原来各向量取常列。

于是 (2) 左侧等于原格真实联合概率用密度 $h^2$ 加权后发生 $D_A$ 的质量极限。支撑于紧内 $A$ 即可，无需同时检验一列扩大的盒，也无需掌握未截断的 $t E h$。

## 两个截幅相乘

将乘子 $M_A$ 的超积正交压到 $\mathcal K_\beta$，记作 $C_A$。它是正收缩，也是角乘子。事实上若 $f_1,f_2$ 在两孔图中支撑不交，则对应代表的绝对值相乘后一阶趋零。可按两者谁较小分区，用 Cauchy 和
$$
                  [\,|f'_1|\wedge |f'_2|\,]=0
$$
得到。这正是[物理包含保持正部](../cofinal/polar.md#实正锥与乘法)。故 $C_A$ 没有跨任何两个不交角集的矩阵元，记其函数为 $m_A$。

对另一个盒 $A'$，逐格恒有 $M_A a_{A'}=M_{A'}a_A$。压到 $\mathcal K_\beta$ 给出
$$
                     m_A W_{A'}=m_{A'} W_A .
$$
两个盒可以相同并选两种代表，所以 $m_A$ 不依赖选取。因 $W_A$ 严格正，固定一个参考盒就得 $m_A=b d_A$。对可数个盒穷竭半空间，$m_A\le1$ 给 $b\le1$。这就证明 (4)。对 $f=H$，
$$
       \int |H|^2 d_A\,dq=\langle v,W_A\rangle= |g(A)|/\kappa ,
$$
最后等式用 $\langle v,e^{z\cdot P_{\rm rad}}v\rangle=1$，故 (2) 成立。由各因子严格正，(2) 取等恰在 $b=1$ 几乎处处。

若 $b=1$，用一列 $A_n$ 穷竭半空间，对 $f'\ge0$ 逐点有
$$
          0\le f'\wedge ct-f'\wedge c a_{A_n}
                                \le f'(1-M_{A_n}).
$$
右侧二阶平方上极限至多 $\int f^2(1-d_{A_n})\,dq\to0$，左侧第二项的强代表给 $f\wedge cW_{A_n}$，所以有 (3)。

反过来，只须对 $f=W_A$ 及 $f'=a_A$ 验证 (3)。对 $0\le x\le1$ 有
$$
              \int_0^1 x(x\wedge c)\,dc=x^2-x^3/2 .
$$
乘 $t^2$，取 $x=M_A$。积分与超滤极限可换，因每个指标的被积项取期望后关于 $c$ 单调且最大值为 $\|a_A\|^2$，等距分割的上下和之差一致趋零。用 (3) 得
$$
 \begin{aligned}
     \lim E[a_A^2 M_A]
        &=2\|W_A\|^2-2\int_0^1\langle W_A,W_A\wedge cW\rangle\,dc\\
        &=\int W_A^2 d_A\,dq .
 \end{aligned}
$$
与 (4) 比较，$b=1$。全程未使用 $t$ 有二阶极限。

## 条件独立的多份试验

给定同一 $\Pi$ 后独立抽取 $k$ 份负半空间，允许每个副本用自己的 $A_j$。有 $b_0=1,b_1=b$ 和一列角函数 $b_k$ 使
$$
      \lim E\left[|f'|^2\prod_{j=1}^k M_{A_j}\right]
             =\int |f|^2 b_k \prod_{j=1}^k d_{A_j}\,dq .           \tag{6}
$$
事实上只须在两个截幅相乘的等式两边同时添入其它因子，压缩后得每个槽各自的比例式，逐槽换成参考盒即可。取各盒相同并递增至半空间，任意 $k,l\ge0$ 时 $M_A^k(1-M_A)^l$ 非负，故
$$
                       \sum_{j=0}^l(-1)^j {l\choose j} b_{k+j}\ge0
                                      \quad q\text{ 几乎处处}.
$$
这些是可数个条件。因此几乎处处存在唯一的 $[0,1]$ 上概率 $\lambda_x$ 使
$$
                   b_k(x)=\int_0^1 z^k\,d\lambda_x(z).
$$
可直接以质量 $\binom nj\sum_{l=0}^{n-j}(-1)^l\binom{n-j}l b_{j+l}(x)$ 放在 $j/n$。总质量由二项式为一，下降阶乘矩除以 $n$ 的同阶下降阶乘正好是 $b_k(x)$，故由紧性和多项式稠密性得到唯一弱极限及其可测性。$b=1$ 就是这份分布集中在端点一。没有预设各次压缩之间可以相乘。

还有一个与[振幅分档 (1)](../pulse/packet.md#同一荷上的同一份尾)的精确联系。令 $Q_t$ 表超积中由满足 $|F|\le C t,\ p_\Pi(F\ne0)\le C/t^2$ 的二阶有界代表所张闭空间的投影。则
$$
      \boxed{\qquad
          \|Q_t f\|^2=\int_{T_\beta}|f(x)|^2
                               (1-\lambda_x(\{0\}))\,dq(x) .
             \qquad}                                                \tag{7}
$$
为证明，固定一只 $A$，用 $\xi_l(u)=1-(1-u)^l$。对每个固定 $l$，$[\xi_l(M_A) f']$ 在该闭空间里。确实 $M_A\ge\delta$ 的概率至多 $\|a_A\|_2^2/(\delta t)^2$，其余处乘子至多 $l\delta$。另由[单侧截幅 (8)](../pulse/lower.md#对所有非负测试的截幅)可把 $|f'|$ 限到 $Ct$，误差随 $C\uparrow\infty$ 消失。

另一方面 $[(1-M_A)^l f']$ 在 $l\to\infty$ 时与所述闭空间渐近正交。可先令 $|f'|\le C' a_A$，因 $W_A>0$，把代表截到此界在 $C'\uparrow\infty$ 后的二阶损失任意小。此时 $(1-M_A)^l|f'|\le C't/(l+1)$，与指定代表的配对至多 $C'C^2/(l+1)$。故 $\xi_l(M_A)$ 在 $f$ 上的弱极限为 $Q_t f$。在配对中用 (6)，让 $l\to\infty$，由 $d_A>0$ 即得 (7)。

若 $t$ 在每行内固定有限，$\mathcal K_\beta$ 在各行磁空间的超积中，并能应用上述分档的标量结论，则 $\lambda_x(\{0\})=1-b_\beta(t)$ 几乎处处。此时即使整份荷的平方质量均在此档，仍只得到零点无原子。要由本页推出 (3)，还须将 (2) 的下界补到指定的球体积。
