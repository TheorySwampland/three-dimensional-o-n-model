# 在一枚远端荷表上比较局部质量

**研究推导，待复核。** 取[共同联合极限](../current/puncture.md#结论)的正质量 $t$。远端是一张固定中性整数荷表 $q$，各点分离，平移后为 $Q=\tau_z q$。近端取 $k$ 只互离且闭包互离的固定小盒 $B_i$，$p=p(\mathbf x)$ 为各盒一枚给定符号单位荷的中性表。取 $A=e^{-T(v)}$，$v\ge0$ 为固定光滑紧支热窗。写
$$
     C_0(p,q;z)=\frac{z(Q+p)}{z(Q)z(p)},\qquad
     C_v(p,q;z)=C_0(p,q;z)\frac{E_{Q+p} A}{E_p A}.
$$
前式是逐点定标抵消后的连续读数。$v$ 可以是[包住近端的高质量壳](margin.md)，本页固定其幅度和位置。

## 结论

对足够大的 $|z|$，有
$$
     \boxed{\qquad
        \int_{\prod B_i}|C_v(p,q;z)-C_0(p,q;z)|\,d\mathbf x
                     \le C_v' \sqrt{E_Q A-EA} .
           \qquad}                                                 \tag{1}
$$
常数可依赖盒与荷表，和 $v$ 的大小。右端根号内非负。只用[全距离棋盘上界](../bound/chess.md#结论)，无须跨两盒的带荷配分下界。

## 远端固定时的正核

在原有限环面，取[和差核 (1)](../gauge/duplicate.md#和差核)再插入 $A_1-A_0$。此核仍为正核。确实在每点独立交换两份模长，用[径向函数差的展开](neutral.md#非负局部响应)。每项另取奇数个负号及奇数个模长差符号，恰好消去奇数个正弦对的总负号。展开后还是相同角单项式的两份积分，荷表和奇偶限制不受模长交换影响。共同的热中心仅乘正常数。以 $Q+2p,Q+2r$ 为两槽的核指标，两函数取一，所得原荷分别是 $Q+p+r,p-r$。将两槽各除以 $\sqrt{z(Q)}$ 和该槽 $z(p)^2$ 或 $z(r)^2$ 后，得到正核
$$
      K(p,r)=\frac{z(Q+p+r)z(p-r)}
                           {z(Q)z(p)^2z(r)^2}
              \left[E_{Q+p+r} A-E_{p-r} A\right].                 \tag{2}
$$
指标可以取任意中性整数荷表，包括空表。这里没有把第一份带荷律当作真空反号对称的律。特别
$$
      K(0,0)=E_Q A-E A,\qquad
      K(p,0)=C_0(p,q;z)[E_{Q+p} A-E_p A] .
$$
把 $Q$ 换成 $p$ 也得 $E_p A\ge EA>0$。

## 可积的对角估计

在每层取热力学极限。积分 $\int_{\mathbf x}$ 在这一层用物理体积元 $\epsilon^{3k}$ 作格和。以下 $r=p(\mathbf y)$。先证
$$
                  \int_{\mathbf x}\int_{\mathbf y}|K(p,r)|\le C_v''   \tag{3}
$$
在格距上极限中一致成立。用 $H_s=e^{E_s/(2c)}z(s)$ 代替 (2) 中各配分比，所得额外因子正是
$$
                         e^{-\langle Q,G(p+r)\rangle/c}.
$$
这是因为 $E_{Q+p+r}+E_{p-r}-E_Q-2E_p-2E_r=2\langle Q,G(p+r)\rangle$。近端两张表之间的相互 Coulomb 奇性完全消掉。远端交叉因子在 $|z|$ 足够大时一致有界。

估计两项热窗分别使用恒等式及不等式
$$
  H_{s,t}\, E_{s,t}A
      = (E_t A)\, H_{s,t+2ev}
      \le (E_t A)\,H_{s,t+2e\|v\|_\infty},
$$
由[逐站质量序](../lattice/pressure.md#两个物质参数的符号)成立，且 $E_t A$ 由[热窗矩](../gauge/thermal.md#结论)控制。设 $a=k\Delta_1$，$a_q=\sum_{i}\Delta_{q_i}$。分母由[固定盒下界](../convex/lower.md#结论)及分离幂次给出
$H_Q H_p^2 H_r^2\ge c'\epsilon^{a_q+4a}$。
分子两项用[全距离棋盘 (1)](../bound/chess.md#结论)。对 $Q+p+r$ 的每枚远端荷取固定小物理球，对所有同盒近端对在两荷距离与一个固定小数的较小者处截断。用[单位荷的空间平均](../convex/chargepair.md#单位荷的空间平均)保留每个小球内的回路，只取对应截断半径平方以下的格步长度。物理截断半径均不超过一，因此只用棋盘指数中已有的非负项。远端各给 $\Delta_{q_i}\log(1/\epsilon)-C$，近端两表合计至少为
$$
          4\Delta_1\sum_{i=1}^k
                \log\big(1+\epsilon^{-1}|\mathbf x_i-\mathbf y_i|\big)-C .
$$
若同胞两荷重合，该项取零。其余荷在各球内的相位平方和误差和该页相同，只用固定总荷数及球间距下界，或用[截断回路](constellation.md#截断回路)将远端先分离。故
$$
               |K(p,r)|\le
                  C_v'''\prod_i(\epsilon+|\mathbf x_i-\mathbf y_i|)
                                                       ^{-4\Delta_1}.
$$
[单荷指数](../lattice/index.md#级数)给 $4\Delta_1<3$，得到 (3)。

在 (2) 中以空表及
$\int_{\mathbf x}\operatorname{sgn}K(p,0)\,[p]$
作 Cauchy–Schwarz，两槽的平方范数分别由 $K(0,0)$ 与 (3) 控制。因而
$$
          \int_{\mathbf x}|K(p,0)|
                   \le (C_v'')^{1/2}(E_Q A-E A)^{1/2}.
$$
左端被积函数除以 $E_p A\ge EA$ 即 (1) 的被积函数。沿共同列送格距到零时，近端各点在互离紧集，远端也已固定。由[带源局部收敛](../current/puncture.md#结论)及 $EA$ 的严格正极限传入 (1)。这一步不需 $p$ 与 $r$ 碰撞时的带源极限。
