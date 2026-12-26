# 标量谱差的截面面积下界

研究推导，待复核。沿用[两块转移](transfer.md)和[标量谱差](spacing.md)的 $N=2,3,4$、有限连通截面 $B$、$r=\lambda_2/\lambda_0$ 及首个非真空标量特征值比 $s$。各层内、层间边强均在给定正紧区间，截面最大度有上界。记 $n=|B|$，$\Delta_B$ 为无权图拉普拉斯矩阵，$\Delta_B^+$ 为去常数后的逆，在常数上取零。置
$$
 R_B=1+\frac1n\left(
    \operatorname{Tr}\sqrt{\Delta_B^+}
                            +\|\Delta_B^+\|_{\rm op}\right).
$$
则有只读上述界和 $N$ 的常数 $C$ 使
$$
       \boxed{\quad r-s\ \ge\
                  \exp[-C n\sqrt{R_B}\log(2R_B)] .\quad}            \tag{1}
$$
$N=2$ 时可略去 $R_B$ 两个因子，取 $\exp(-Cn)$。在 $L\times L$ 自由或周期正方截面，$R_B\le C$，故三、四分量也有
$$
                           r-s\ge e^{-CL^2}.
$$
证明只要求正强度，不要求截面在有序或无序的某一侧。圆周临界自由方截面另有[更强的负幂界](../../../ising-to-o-n/work/large-charge/neutral.md)。

## 一条竖边的贡献

记 $\xi=R(\psi_s\wedge\psi_0),\ g=|\xi|$，绝对值在各自伴核上取。$f_\pm=(g\pm\xi)/2$ 在[正锥](transfer.md#核的正锥)内且正交。写 $\mathcal M,\mathcal V$ 为双层的层内乘子和层间算子，$\mathcal P=\mathcal M\mathcal V\mathcal M/\lambda_0^2$。在任意 $o\in B$ 置
$$
         v_o=R(q_o\otimes1-1\otimes q_o),\qquad
                  J_o(f)=\langle v_o,\mathcal M f\rangle .
$$
由两份分别标量，$J_o(\xi)=0$，故 $J_o(f_\pm)=J_o(g)/2$。

在层间只取此点第一块的两枚副本，并在两端的次序号 Walsh 指标中分别取 $\{o\}$。[常角分块 (6)](transfer.md#两个非零正向量之间的严格性)的计算给
$$
     \langle u,\mathcal V w\rangle\ge
             \frac{a_o^2}{16}\langle u,v_o\rangle\langle v_o,w\rangle
                       \qquad (u,w\in\mathcal C).
$$
确实 $v_o=4p_od_o\eta_o$。在符号块，所取项的系数为 $4a_o^2 p_od_op_o'd_o'$。若第一块是圆周，仅用余弦项的平方，在常角不变空间上两列各付因子 $1/2$。其余贡献非负。因而
$$
 \begin{aligned}
        r-s&\ge\langle g,\mathcal P g\rangle-\langle\xi,\mathcal P\xi\rangle\\
          &=4\langle f_+,\mathcal P f_-\rangle
                 \ \ge\ \frac{a_o^2}{16\lambda_0^2}\,J_o(g)^2 .
 \end{aligned}                                                       \tag{2}
$$
$\lambda_0\le e^{Cn}$，只须下界 $J_o(g)$。

以下可设 $s\ge r/2\ge c>0$。说明后一个统一界。取无限时间平稳柱，在两个相邻时间层的同一位置读 $X_uY_u,X_vY_v$。给定各点全部坐标的绝对值，两个坐标的符号分别为铁磁 Ising，由直键下界，四点均值至少为 $c\,\mu(X_u^2 Y_u^2 X_v^2 Y_v^2)\ge c'$。可先在有限自由时间柱使用再送时间端趋远。末步由两点的有界条件密度。读数为二阶球谐，故 $r\ge c'$。若无非真空标量，或 $s<r/2$，则 (1) 已成立。下文各归一化特征函数 $\psi_0,\psi_s$ 的一致范数至多 $e^{Cn}$，由有界转移核和本征方程即得。

## 计量一列所需的角频率

在每份无序半径和一维块 $\delta$ 给定后，写 $D$ 为 $\xi$ 的任一个实对称核，在各自的 Walsh 和角奇偶分块上使用。单列选实正交基，每个圆周块取常数及
$\sqrt2\cos(m\cdot\alpha),\sqrt2\sin(m\cdot\alpha)$，
其中整数频率 $m$ 的和为零，每对 $\pm m$ 只取一个。所有块的基向量取张量积，记为 $e$。用
$$
                     \|D e\|_2^2=\||D|e\|_2^2
$$
作权，遍历各分块和基向量，并对半径、$\delta$ 按底测度积分，得总量一的概率。以下期望均按此概率。

第一，对每个圆周块有
$$
            \mathbb E\, m^{\mathsf T}\Delta_B^+ m
                       \le C nR_B .                                \tag{3}
$$
将 $\Delta_B$ 的正谱按 $R=1,2,4,\dots$ 分组。在 $R\ge2$ 时取 $R^{-2}\le\lambda<4R^{-2}$，$R=1$ 收下全部 $\lambda\ge1$。若 $h$ 是该组内任一实单位向量，在这一块的一列角度作虚平移 $\alpha\mapsto\alpha+\mathrm i R h$。这相当于对两份原角作同样的虚平移。在物理层的特征函数中使用 $R$ 步转移的积分方程，将第 $t$ 层的角积分路径移至虚部 $(R-t)h$。中间各角的被积函数整且周期，最后一层未动。每一层内角差的虚部平方和至多
$R^2\langle h,\Delta_B h\rangle\le C$，层间的虚部差平方和为一。因此每项的虚部差有界，用 $\cosh x-1\le C x^2$，移后全部转移核的乘积绝对值至多是原实乘积的 $e^{CR}$ 倍。用 $T^R$ 的范数 $\lambda_0^R$ 及 $s\ge c$，移后的 $\psi_s,\psi_0$ 二阶范数至多为 $e^{CR}$，所以对 $\xi$ 也有同样估计。

对两种虚平移号取平均，角 Fourier 的 Parseval 公式给
$$
                  \mathbb E\cosh(2R\, m\cdot h)\le e^{CR}.
$$
$\xi$ 是自伴核，故两列任取一列的平方和权相同。在一组的正交本征基中，每次取至多 $R$ 个向量张成子空间 $W$，记投影为 $\Pi_W$。在其单位球面取半径 $1/2$ 的网，点数至多 $5^R$，每个 $m$ 有 $\|\Pi_W m\|\le2\max_{h\ \rm 网点}|m\cdot h|$。由上式和并界，
$$
           \Pr(\|\Pi_W m\|\ge v)\le 2 e^{C'R-Rv},
              \qquad \mathbb E\|\Pi_W m\|^2\le C'' .
$$
因此该谱组若有 $n_R>0$ 个本征方向，对 (3) 左侧的贡献至多为 $CR^2(1+n_R/R)$。按二进制求和，第一项由 $\|\Delta_B^+\|_{\rm op}$ 控制，第二项由 $\operatorname{Tr}\sqrt{\Delta_B^+}$ 控制，得到 (3)。

第二，对每个块的 $p_i,d_i$，
$$
        \mathbb E\sum_i \left|\log(p_i d_i)\right|^2\le C n .       \tag{4}
$$
上述概率的无序半径边缘就是 $|\psi_s\wedge\psi_0|^2$ 乘底测度再投影的边缘。两份各自旋转不变，所以在固定一点，两根自旋恰为独立均匀方向。$4p_i d_i$ 在每块都是两份平方长度的差的绝对值。独立 Beta 变量在长度 $t$ 的任意区间的质量至多 $C\sqrt t$，这就给出 (4)。

因此至少一半的质量同时满足各块的
$$
  m^{\mathsf T}\Delta_B^+m\le Cn R_B,\qquad
                 \sum_i|\log(p_i d_i)|^2\le Cn .                    \tag{5}
$$
在无圆周块时取 $R_B=1$ 即可。

## 生成指定的单列函数

固定满足 (5) 的一份分块及 $e$。在每个圆周块上取整数边流 $j$，散度为 $m$，且
$$
                         \sum_{a\in E(B)}j_a^2\le Cn R_B .
$$
确实先取实流 $\nabla\Delta_B^+m$。非整数流值的边若仍有剩余，则因每点散度为整数，所余非空分支最小度至少二。沿一条圈调整至至少一条边碰到整数，不让其它边离开原来上下整数之间的区间。有限次后得到所需流。

于是 $e$ 可用层边角差的正余弦单项式展开，复指数中每条边用 $|j_a|$ 次，再取实部或虚部即可。在一维块上用不重复的树边完成 Walsh 奇偶。最后按照[常角分块的构造](transfer.md#两个非零正向量之间的严格性)，用至多 $n-1$ 条树边各添两枚副本调整次序号，必要时展开 $\cos^2+\sin^2$。这样所用的每个单列乘子 $g_\nu$ 在 $\mathcal M$ 中都能将给定分块送到标记点 $o$ 的常角分块。并且
$$
     e=\sum_\nu b_\nu g_\nu,\qquad
      \sum_\nu |b_\nu|\le e^{C n\sqrt{R_B}},\qquad
      \sum_a l_a^2\le C n R_B ,
$$
其中 $l_a$ 是每一项中边 $a$ 使用的总次数。第一条系数界由 $\sum_a l_a\le Cn\sqrt{R_B}$ 及二项式展开。

写 $K=n\sqrt{R_B}\log(2R_B)$。上述每项在双列中出现为正数乘 $g_\nu(\alpha)g_\nu(\gamma)$，该正数至少 $e^{-CK}$。单边强度有下界，阶乘损失的对数至多
$$
          \sum_a l_a\log(2+l_a)\le C K .
$$
最后一步对权 $l_a/\sum l_a$ 用 Jensen，再用 $\sum l_a^2\le C nR_B$；若和为零则无损失。半径乘积的对数费用至多
$$
         C\sum_i\left(\sum_{a\ni i}l_a\right)
                      \sum_{\rm 块}|\log(p_i d_i)|
                  \le Cn\sqrt{R_B}
$$
由 (5) 和有界度即得。$v_o$ 自身的一份差也只付 $e^{C\sqrt n}$。

记 $J_o(g)$ 在固定半径和 $\delta$ 的被积函数为 $j_o(g)$。正锥给出每个 $\nu$ 的下界 $j_o(g)\ge e^{-CK}\langle g_\nu,|D|g_\nu\rangle$，使用 $|D|^{1/2}$ 后的三角不等式，有
$$
     j_o(g)\ge e^{-C'K}\langle e,|D|e\rangle
                      \ge e^{-C''K}\|D e\|_2^2 ,
$$
末步用 $\|D\|_{\rm op}\le \|D\|_{\rm HS}\le e^{Cn}$。可用的分块和单列向量总数至多 $e^{CK}$，因为 (5) 中的整数流给 $\sum_i |m_i|\le Cn\sqrt{R_B}$，而 Walsh 及奇偶标签个数至多 $e^{Cn}$。将下界在这些项上平均，再积分，用 (5) 所占的质量，得 $J_o(g)\ge e^{-C K}$。代回 (2) 即证 (1)。

最后，边长 $L$ 的方截面上，自由或周期图拉普拉斯的非零特征值按标准余弦或 Fourier 基编号后都至少为 $c(j^2+k^2)/L^2$，周期取绝对值最小代表。因此逆的范数至多为 $CL^2$，逆平方根的迹按方环求和也至多 $CL^2$，即得文首所述。
