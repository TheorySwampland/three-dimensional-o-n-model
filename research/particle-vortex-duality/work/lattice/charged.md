# 短距外荷下的真实磁通和热场

**研究推导，待复核。** [无质量标量行列式](determinant.md)的反向不等式本身控制相对熵。保留原 GG 作用及所有周期扇区，得到同一中性荷簇附近规范变量的联合律，并接入[全轴物理质量](../gauge/thermal.md)。

## 量词和估计

在[同一 GG 选族](determinant.md#结论)取任意有界物理质量平移。固定有限个非零整数荷 $d_j$，$\sum_j d_j=0$，放在直径至多 $R\ge1$ 的一组点上，直径用最大范数格步计。中心可随格距改变。取
$$
        10R\le L\le g^{-2/3},\qquad \eta=g^2L^3+R^2/L .
$$
常数只依赖固定参数区间和荷列表。以某个荷为中心取原格 $L$ 盒 $\Lambda$。在边长 $n$ 的环面，$u_n=-D G_n q$，$E_{q,n}=\|u_n\|^2$，记 $\mathbb P_0,\mathbb P_q$ 为分别归一的真空与带荷概率，$H_{q,n}=e^{E_{q,n}/(2c)}z_{q,n}$。$\mathcal D(q)$ 仍按[全格回路和 (1)](determinant.md#结论)定义，取从一个基点连往各荷的整数路径和 $s$ 使 $\partial s=q$。总长度 $O(R)$，各段沿坐标轴。置
$$
       A_n=-2\pi\mathcal R^*G_n s,\quad
                       h=n^{-3}\sum_x s(x) .
$$
$\tau$ 表示给整数面加 $*^{-1}s$，紧链角加 $A_n$ 并补偿主值整跳，复标量不动。它使 $X$ 增加 $u_n+h$。记 $\mathcal B$ 为全部规范变量及 $\Lambda$ 外全部复标量的代数，标量角如常恢复。则
$$
\begin{aligned}
   \limsup_{n\to\infty}|\log H_{q,n}+\mathcal D(q)|&\le C\eta,\\
   \limsup_{n\to\infty}
        D\big(\mathbb P_0|_{\mathcal B}\,\Vert\,
                  (\tau^{-1}_*\mathbb P_q)|_{\mathcal B}\big)
                                 &\le C\eta .
\end{aligned}                                                       \tag{1}
$$
这里 $D$ 是相对熵，$\tau^{-1}_*$ 表示按逆变换推前。特别，两份律的总变差至多 $C\sqrt\eta+o_{n\to\infty}(1)$。在每层取共同周期聚点时，对全部实磁通 $X-u$ 和盒外全部模长，这个总变差比较可去掉 $h$。确实，对有限多个变量先取有界连续读数，$h$ 逐点消失；再由有限维正则性及递增柱代数推广到总变差。

这是[两点行列式估计](determinant.md)的同一证明。多荷时，路径和的 $\ell^2$ 势界由固定多项相加得到，每根点的远端回路界仍用到最近荷的距离，故 (4)–(7) 的估计原样成立。具体地，写 $\Delta S$ 为积分掉盒内复标量以后，拉回的带荷负对数密度减真空负对数密度，再减 $E_{q,n}/(2c)$，两份密度暂不除配分。则
$$
       D\big(\mathbb P_0|_{\mathcal B}\,\Vert\,
                  (\tau^{-1}_*\mathbb P_q)|_{\mathcal B}\big)
                  =\log H_{q,n}+\mathbb E_0\Delta S .
$$
[试测度估计](determinant.md#用真空作带荷的试测度)给 $\mathbb E_0\Delta S\le\mathcal D(q)+C\eta+o(1)$，而[去掉部分势](determinant.md#行列式给出的下限)给 $\log H_{q,n}\le-\mathcal D(q)+C\eta+o(1)$。这证明 (1)。

## 正实源下的上界

设 $v$ 为任意实边表，$P$ 是到闭流的投影，$a=\sqrt c\|Pv\|$。设
$$
      T(f)=e\epsilon^2\sum_x f_x(r_x^2-m_{N,0})
$$
用[全轴热场的共同中心](../gauge/thermal.md#结论)，$f$ 为实表，幅度有界，支撑在固定物理紧集内。允许逐层改变这个表。则
$$
   \log \mathbb E_q e^{T(f)+\langle v,X-u_n\rangle}
       \le \log\mathbb E_0 e^{T(f)}
           +\tfrac12 a^2+C(\eta+\sqrt\eta\, a+g^2 L^2 a^2)+o(1)
                                                                    \tag{2}
$$
对有界 $a$ 一致，$o(1)$ 仍指固定层 $n\to\infty$。

先吸收 $T(f)$，把分子的二次势逐点改成 $m_{{\rm b},x}^2=m_{\rm b}^2-2e\epsilon^2 f_x$。将改势后的带荷带源积分除改势后的无源真空，另乘 $e^{E_{q,n}/(2c)}$。此量随每个 $m_{{\rm b},x}^2$ 不减。确实，在[径向差的符号证明](pressure.md#两个物质参数的符号)中，第一份取 $q$，第二份取零，额外因子
$$
        e^{\langle v,X\rangle}
              =e^{\langle v,S\rangle/2}e^{\langle v,D\rangle/2}
$$
恰好分成[和差核](../gauge/duplicate.md#和差核)的两份相同实函数，平方非负性保持。常数位移 $u_n$ 不影响符号。

因此可以把全格质量平方升到 $C_*g^2$，仍只在一个盒内去掉四次势。被积函数非负，真空付出的对数代价仍至多 $Cg^2L^3$。在[回路二次式估计](attenuation.md#改权之后的高斯支配)中把最后带荷高斯公式里的 $\ell$ 换成 $\ell+Pv$，而真空下界保持不变。由 $\|Q\|\le C L^2$，$c\|\ell\|^2\le Cg^2 L^2\mathcal D_\Lambda\le Cg^2L^3$，这个额外指数至多
$$
                \tfrac12 a^2+C(g^2L^3+gL^{3/2}a+g^2L^2 a^2).
$$
用 (1) 除回**原始** $H_{q,n}$，保留改势真空除原真空的 $\mathbb E_0 e^{T(f)}$ 即得 (2)。即使 $H_{q,n}$ 趋零，该界仍不损失其逆幂。

## 与真实热场的联合读数

设 $\eta\le C_1$，取任意固定数目的上述热场测试及实磁通测试 $v$，$\sqrt c\|v\|$ 有界。将带荷下的磁通改读为 $X-u_n$，真空下读 $X$。对这两组变量，复指数矩之差在每个固定复源紧集上满足
$$
       \left|\mathbb E_q e^{T(f)+\langle v,X-u_n\rangle}
             -\mathbb E_0 e^{T(f)+\langle v,X\rangle}\right|
                 \le C\sqrt\eta+o_{n\to\infty}(1) .                 \tag{3}
$$
这里把各复源系数分别并入 $f,v$，允许外乘两份相应的有界 $\mathcal B$ 读数，即带荷下取 $F\circ\tau^{-1}$，真空下取 $F$，$|F|\le1$。Cauchy 公式给各固定阶混合矩的同一误差。

先把 $f$ 在 $\Lambda$ 内置零。取 $P_1,P_2$ 为 (1) 的两个边缘，任一共同读数 $U$ 满足
$$
 |E_{P_1}U-E_{P_2}U|
   \le \sqrt{2(E_{P_1}|U|^2+E_{P_2}|U|^2)D(P_1\Vert P_2)} .
$$
这是分解两密度平方根之差乘和再用 Cauchy–Schwarz。$\langle v,h\rangle=o(1)$。二阶指数矩由 (2)、真空高斯支配和[热场压强界 (4)](../gauge/thermal.md#从压强到全部紧支窗)一致控制。去掉内盒的误差也至多 $C\sqrt\eta+o(1)$。确实，对 $f$ 的盒内部分 $f_1$，实部及虚部逐一用 (2) 的 $v=0$，在两种符号下得
$$
      \mathbb E_q |T(f_1)|^2
            \le C(\epsilon^3 L^3+\eta)+o(1)
            \le C'\eta+o(1)
$$
因为 $x^2\le e^x+e^{-x}-2$，真空亦然。插值 $\lambda f_1$ 从零到一，对导数用同一指数矩界和 Cauchy–Schwarz 即得 (3)。

若 $1\le R=o(g^{-1/3})$，取 $L\asymp\sqrt{R/g}$，则 $\sqrt\eta=O((gR^3)^{1/4})\to0$。对固定光滑紧支真实单位磁通测试 $v_b=\epsilon V_i(\epsilon x_b)$，连确定的 $u_n$ 也可去掉。取热力学极限后
$$
                    |\langle v,u\rangle|\le C\epsilon R .
$$
确实，求和分部后 $|D^*v|\le C\epsilon^2$，而 $Gq$ 可写成 $O(R)$ 份格点 Green 核一阶差分，在固定物理盒上的格点绝对和每份至多 $C/\epsilon$。故在原真空的每条联合连续子列上，按各自配分归一的这组短距中性外荷给出相同的光滑磁通和热场联合连续律。若将带荷分子只除真空配分，必须另乘 $z_q$，其中还有 (1) 的全部点自能与交叉项。上述结果没有把两个物理上仍分离的外荷从测度中消去。
