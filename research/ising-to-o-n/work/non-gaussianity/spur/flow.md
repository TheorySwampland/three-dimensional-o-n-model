# 无场普通桥的整段变差由条件平面上的两次一访控制

**研究推导，待复核。** 采用[负半径导数 (1)](radial.md)的三、四分量零场有限图、$D,K,\theta$。初态 $q_i=1$，令
$$
      V_1(f,f)=1,\qquad W=V_1(w,f)>0,\qquad
      d=1-\langle X_f^4\rangle/3,\qquad w,f\ge0 .
$$
对从 $w$ 到 $f$ 的[单实轴普通桥](../amplitude/transverse.md#窗桥和场)用 $W$ 归一成**无场**概率。沿实际时间读一条样本，在任意步的停留中也可以停止，当前半径平方 $q=1-T^-$。记 $\mathrm{TV}$ 为从初态到读完的通常一维函数全变差，即各分段绝对变化的和的上确界。

按[两块染色 (1)](../traceaxis/color.md#一份公共的底层测度)取原始第一平面的平方振幅 $A$，记分布为 $\rho$。给定 $A$ 后只在这个 XY 图上记
$$
     V_A=\langle X_f^2\rangle_{2,A},\qquad
     H_i^A(g,h)=\langle\bar z_i^2 z_g z_h\rangle_{2,A};
$$
磁腿包括实际半径。对点集 $E$ 记
$$
 \mathcal B_E=\frac1{4W}\sum_{i\in E}
                  \mathbb E_\rho H_i^A(w,f)\,H_i^A(f,f),\qquad
 \mathcal L_E=\frac1{4W}\sum_{i\in E}
                  \mathbb E_\rho H_i^A(w,f)\,V_A .
$$
前者相当于给定一份振幅，独立抽两条不归一的平面普通桥，在同一点各取一次时间。它保留同一份振幅，不能直接把两次读数的均值相乘。

## 估计式

任取非负分拆 $f=\sum_j f_j$，则
$$
 \boxed{\quad
 \mathbb E_0\sum_{jk}\mathrm{TV}\big(V_q(f_j,f_k)\big)
 \le \sqrt d+C_\theta\,\mathcal B_{\rm all}^\theta
                              \mathcal L_{\rm all}^{1-\theta}.
 \quad}                                                              \tag{1}
$$
由[固定投影比例的双向导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)，下文也可对四分量取 $\theta=1$，而且可以直接将**绝对值**导数用于 (3) 之后的全部估计。因此三、四分量都可得
$$
       \mathbb E_0\sum_{jk}\mathrm{TV}_E(V_q(f_j,f_k))
                   \le C\mathcal B_E
$$
其中 $\mathrm{TV}_E$ 只在活动点属于 $E$ 时累积。更局部地，把变差改成**正变差**，只在活动点属于 $E$ 时累积，右侧可去掉 $\sqrt d$，两个和也都只取 $E$。停止、筛选或依当前记录选少于全部的窗口对时，可以先用全部非负变差放大。这是充分条件，当前没有证明这些同振幅的乘积和在临界高度试验中趋零。

## 恢复当前点的半径

对 $0\le a\le1$，记 $a^{(i)}$ 为只把 $i$ 坐标换成一，$\widehat H_i(a)=H_i^{a^{(i)}}(f,f)$。有
$$
  H_i^a(f,f)\le C a_i^2\widehat H_i(a),\qquad
  H_i^a(f,f)\ge c\widehat H_i(a)\quad(a_i\ge1/2).                    \tag{2}
$$
第一式在平面有向流分子中直接提出半径。两枚指定负腿在 $i$，若另有 $k\le2$ 枚正腿也在 $i$，至少还需 $2-k$ 枚相邻边半边，合计至少四枚；分母变化有界。第二式可逐个正腿位置证明。在恢复半径后的有源流上，$i$ 的相邻边总重数的一阶矩一致有界，见[有源度数 (3)](../../large-charge/shellpower.md#有源度数对荷数的依赖)。其证明按单边使用，只需边强有界和总正荷数至多二；这里求和再用度数界。降低 $a_i$ 至 $1/2$ 至少保留固定比例的分子，由 Jensen 或截断重数即可。原分子为零时无须估计。

对路径历史 $\mathcal H$，第一色起始振幅记为 $A^+$，即将整条桥归给第一平面时的原振幅。由[后验上下界 (5)](../traceaxis/color.md#上下界与最大误差)，因 $\widehat H_i$ 和 $V_A$ 都递增，
$$
     \frac{U_i^q(f,f)}{q_i^2}
          \le C\mathbb E_0[\widehat H_i(A^+)\mid\mathcal H],
          \qquad
     V_q(f,f)\le\mathbb E_0[V_{A^+}\mid\mathcal H].                    \tag{3}
$$
第一式先将当前图的二荷读数按两块振幅条件化，当前第一块的平方振幅在 $i$ 处不超过 $q_i$，用 (2) 第一式后才用后验界。对于停留中已经消耗一段时间的历史，未读的本次停留等于原停留减去该段。在绝对时间密度中这是平移 Lebesgue 变量，故同一后验公式继续成立。特别可在每步用已消耗的确定时间，加上本次停留长于它的事件，再作积分。

## 正变差与总变差

以 $dt$ 表示当前点 $i$ 的时间微元。由[负半径导数 (1)](radial.md)或[投影比例法 (1)](../traceaxis/slope.md#普通两点和一枚标记)及 (3)，把所有分拆项加在一起的正变差期望至多为
$$
 C_\theta\ \mathbb E_0\int_{i\in E}
      q_i^{\theta-1}
      \mathbb E_0[\widehat H_i(A^+)\mid\mathcal H]^\theta
      \mathbb E_0[V_{A^+}\mid\mathcal H]^{1-\theta}\,dt .
$$
对路径和时间作 Hölder，再用条件期望消去历史。每一处的积分
$\int_{i}q_i^{\theta-1}dt=(1-(1-T_i)^\theta)/\theta\le T_i/\theta$。
故只需估计
$$
    \sum_{i\in E}\mathbb E_0[T_i\widehat H_i(A^+)],\qquad
    \sum_{i\in E}\mathbb E_0[T_i V_{A^+}].
$$
后者正是 $\mathcal L_E$。前者等于
$\sum_{i\in E}\mathbb E_\rho[H_i^A(w,f)\widehat H_i(A)]/(4W)$，两式都是先按振幅读平面桥再用[一访 (5)](../traceaxis/active.md#普通链的绝对时间)。给定 $A_{\ne i}$ 后，$A_i\ge1/2$ 的条件概率有统一正下界，因为两块条件角度配分的局部倍率有界。利用 $H_i^A(w,f)$ 随 $A_i$ 不减，以及 (2) 第二式，便以 $C\mathcal B_E$ 控制前者。

总变差等于初值减末值再加两倍正变差。末态的 $V_q(f,f)$ 平均恰为 $\langle X_wX_f^3\rangle/(3W)$，由[磁腿配对](../amplitude/transverse.md#精确的后验与两条解析界)或给桥一色、另两腿正交色直接得到。按[一根外腿 (1)](../amplitude/tilt.md#一根外腿的高阶相对估计)，这个平均至少为 $1-\sqrt d$。对分拆求和后即得 (1)。
