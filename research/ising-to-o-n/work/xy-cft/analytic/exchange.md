# 同距二点消去相邻两次细化的所有比例

**研究推导，待复核。** 取[两份奇标记 (1)](wedge.md#单腿的两种读法)的 $J,r,\widetilde M,M,u,d$，仍从第 $-J$ 层起用同一形式联合实验 $\nu$，以 $\widetilde M_u,M_{u,d}$ 表父、子读数，$|d|\le 2b$。本页的系数保留任一给定有限阶。记 $O_\delta$ 表至多 $C e^{-\delta J}$，正指数可依赖所需阶及矩且逐次减小。写 $D$ 为离 $b^{J-1}r e_1$ 最近的整数位置，$D'$ 为离 $b^J r e_1$ 最近的整数位置，取整对整位平移协变。用同色参考
$$
 \begin{aligned}
    \widetilde B^2 &=\nu(\widetilde M_0^1\widetilde M_D^1),&
                B^2 &=\nu(M_{0,0}^1 M_{D,D'-bD}^1) .
 \end{aligned}
$$
两份开方取正的零次。右边只读两处原始标记，已经各除以 $c_{S b^i} n_{rS}$。以后以这两份 $B$ 除各标记时，原先的实归一完全消失。

## 逐位置的同一比较

对任一预定有限 $p$，在[该处所用的共同末环](wedge.md#单腿的两种读法) $Y$ 上，
$$
 \boxed{\qquad
      \left\| \frac{E_\nu[M_{u,d}^a\mid Y]}{B}
                   -\frac{E_\nu[\widetilde M_u^a\mid Y]}{\widetilde B}
        \right\|_{p,q}=O_\delta .
       \qquad}                                                       \tag{1}
$$
允许 $u$ 在 $C b^J$ 内任取，$d$ 满足上述限制。所有分母的零次均为 $1+O_\delta$，正次及倒数在各固定次数至多 $e^{o(J)}$。

先说明两点的上盖。相隔 $D$ 的两个父位在实际尺度的距离为 $r+O(b^{1-J})$。在各自圈上先作条件预测，按[隔环的形式塔式 (2)](wedge.md#环链及无插入段)及 $O(e^{C J})$ 的原始标记模界，全部两点式在换成末环预测后只付 $O_*$。再用[稀疏矩 (1)](thread.md#所有固定矩)和[奇腿矩 (1)](wedge.md#单腿的两种读法)，即得各次 $e^{o(J)}$。在零次，[实际恢复 (6)](resolve.md#在实际壁还原每一腿)和[互离腿与取整 (2)](ring.md#归一和真壁)给所有父父、子父及子子配对均为 $1+O_\delta$。这些证明中可直接按各自的 $c_{S b^i}n_{Sr}$ 取单位，标记在同一小壁上的首项就是自旋除以 $n_{Sr}$，故允许使用两种不同格长。各额外位移至多 $C b^{1-J}$，相对 $r$ 仍指数小。

对给定 $u,d,a$ 记 $\widetilde F_u,F_{u,d}$ 为两种输出。用另一父位 $u+D$ 上的 $\widetilde F_{u+D}$ 构造线性泛函
$$
                \psi_u(A)=\nu(A\,\widetilde F_{u+D}) .
$$
两处末环互离，$A$ 只读 $u$ 处的环。对形式函数，$\psi_u$ 各阶按 Hölder 仅付 $e^{o(J)}$ 乘 $A$ 在 $q_Y$ 下的某个固定矩。即使要在反对称积的一份拷贝上施加 $\psi_u$ 也只需相同矩，因为它在该环有密度 $E_q[\zeta_{Y,Y'}\widetilde F_{u+D}\mid Y]$，$Y'$ 为另一环。$\psi_u(\widetilde F_u)$ 的零次有严格下界。把[反对称积 (1)](wedge.md#单腿的两种读法)送入 $1\otimes\psi_u$，即有
$$
                F_{u,d}=\lambda_{u,d}\widetilde F_u+O_\delta,\qquad
                  \lambda_{u,d}=\psi_u(F_{u,d})/\psi_u(\widetilde F_u).
                                                                    \tag{2}
$$
在所用各有限矩均成立。把 $\psi_u$ 的分子分母还原为两个原始标记，费用 $O_*$。这两个读法都只是第 $-J$ 层字母与本地私有处理。整体平移 $-bu$ 位时，父位所用通道也恰是中心的同一通道。由[大盒平移 (1)](lattice.md#结论)，$\lambda_{u,d}=\lambda_{0,d}+O_*$，不需环与父位的几何位置具有平移协变性。颜色互换由实际及形式对称，故省略颜色的下标。

## 取整偏移

写 $\lambda_d=\lambda_{0,d}$。在 $0,D$ 处都取同一个 $d$，由 (2) 与稀疏矩，
$$
         \nu(M_{0,d}^1 M_{D,d}^1)=
                              \lambda_d^2\widetilde B^2+O_\delta .
$$
左侧的两枚细标记是 $d=0$ 读法的整体细格平移，故对 $d$ 不变到 $O_*$。$\lambda_d$ 和 $\lambda_0$ 的零次都为 $1+O_\delta$，各次至多 $e^{o(J)}$。在截断代数里除以 $\lambda_d+\lambda_0$，给 $\lambda_d=\lambda_0+O_\delta$。再在 $0,D$ 两处分别取 $0,D'-bD$，后者在允许范围内。得到 $B^2=\lambda_0^2\widetilde B^2+O_\delta$，取正零次的平方根，(2) 即成 (1)。每次只比较同一个腿单位 $r$，没有把两个不同尺度上的比例识别成同一常数。
