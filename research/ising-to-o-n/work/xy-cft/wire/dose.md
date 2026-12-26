# 真实带场路的横向核对一枚体窗的下降

**研究推导，待复核。** 沿用[真实正场桥](field.md#直接读正场中的一访)的三维 $\beta_\chi$、W、完整邻域 $B$、边长 $s$ 的立方格块 $Q$ 及保护下界 $\delta>0$。$h$ 是当前非负纵场。给定任意两枚非负端 $x,y$，用 $\mu=\mu_{xy,h}$ 记真实横向路，取
$$
               Z=\frac1{\Gamma_s}\sum_{i\in Q} T_i,\qquad
                 H_\perp=\int Z\,d\mu .
$$
$f,g$ 为支于 $Q$ 且每点至多 $C/s^3$ 的两张概率表，$m_f=\langle X_f\rangle_h$。用 $G_h$ 表当前场下的复点积，$K_h$ 表横向核。$p=p(\gamma)$ 表抽出横向路后留下的实际半径，带上标 $p$ 表示在仅去掉该路的图上计算，仍带原场及余半径。

## 结论

若 $m_f,m_g\le\epsilon a_s$，$\epsilon>0$ 只需依赖 $C,\delta$ 和模型参数并取得充分小，则
$$
  \boxed{\qquad
    \mu\{ Z\ge c,\ G_h(f,g)-G_h^p(f,g)\ge c g_s\}
                           \ge c H_\perp .
    \qquad}                                                        \tag{1}
$$
这里以及下文 $g_s=a_s^2$。取 $f=g$，在初图纵场上增加 $(t/a_s)f$，对任意固定 $A<\infty$ 和 $0<t\le A$，
$$
   \boxed{\qquad
      K_h(x,y)-K_{h+(t/a_s)f}(x,y)
            \gtrsim_A t^2 H_\perp .
   \qquad}                                                         \tag{2}
$$
按[两窗等价 (5)](field.md#直接读正场中的一访)，右侧 $H_\perp$ 与 $g_s^{-1}W_h(xf\mid yf)$ 可比。特别这里不需要 $G_0(x,y)$ 与 $K_h(x,y)$ 可比，也不用 $G_0(x,y)$ 替换实际一访。若有 W 与标准柱曲率界，且某一充分大的固定倍数邻域内场至多为 $A_0/(s^3a_s)$，则可在边长为充分小固定倍 $s$ 的子格块上使用这两式，常数可依赖 $A_0$。此时先取[场路保护 (3)](field.md#完整格块的保护)和 $m_i\lesssim_{A_0}a_s$ 的常数，再缩小子格块以满足所需的小量。

## 按一条路和全部场路的两种次序

用 $D$ 表所有场腿间的路消耗的时间表，$\mathcal E_B$ 表 $D$ 在 $B$ 上全零。初始平方半径记作 $q$。暂以 $G[b]$ 表平方半径 $b$ 时撤场后的复点积。联合读取横向路和所有场路，期望记为 $\mathcal J$，含横向指定配对的未归一质量。先抽场路时，横向路是平方半径 $q-D$ 的零场实路。在 $\mathcal E_B$ 上用[零场的一访与局部损失 (2)](loss.md#结论)，再用[保护 (4)](field.md#完整格块的保护)，得
$$
 \mathcal J\!\left[
       \mathbf1_{\{Z\ge c_0\}}\big(G[q-D](f,g)-G[q-D-T](f,g)\big)
            \right]\ge c_1\delta g_s H_\perp .                      \tag{3}
$$
确实先在左侧保留 $\mathcal E_B$，在每份余图上得到其零场路上的一次积分。对这些一次积分使用保护下界。$c_0,c_1$ 只用零场估计，去掉保护事件时两点损失非负。

现在改为先读指定横向路。给定这条路，$p^2=q-T$。余场路按这张图的带场配对读，所以
$$
  \mathcal J\big[G[q-D-T](f,g)\mid\gamma\big]=2K_h^p(f,g).
$$
这是[先抽场路 (1)](../pole/unmarked.md#先抽场路)的另两枚横腿。另一方面 $G[q-D]\le G[q]\le G_h$ 逐点成立。由此 (3) 左边至多为
$$
  \int_{\{Z\ge c_0\}}\left[
       G_h(f,g)-G_h^p(f,g)+\langle z_f z_g\rangle_{p,h}
                          \right]d\mu .
$$
同号项上界为 $m_f^p m_g^p\le m_fm_g\le\epsilon^2g_s$，见[正场同号界](../antibubble/maximum.md)。只在 $\{Z\ge c_0\}$ 保留此误差，其积分至多 $\epsilon^2 g_s H_\perp/c_0$。取 $\epsilon$ 小吸收。又 $G_h(f,g)\le G[q](f,g)+m_f m_g\lesssim g_s$，故 (1) 成立。这一步不需要逐份比较恢复场路振幅前后的两个损失。

## 新增的同向场

令 $w=(t/a_s)f$，$D_h(w)=\langle e^{X_w}\rangle_h$。按新增场的幂展开，全部复磁矩的损失由 Ginibre 非负。只保留二次异号项有
$$
             D_h(w)-D_h^p(w)\ge\frac{t^2}{4g_s}
                                 [G_h(f,f)-G_h^p(f,f)] .
$$
另由[纵向协方差的上界](../../lee/response.md)，沿 $w$ 方向的对数增压二阶导数至多是撤场后相应横向二点，故
$$
                     D_h(w)\le \exp(\epsilon t+C' t^2).
$$
[指定横向实路](../arm/vacuum.md#记号与抽路)的终点不变，余图的场增压给
$$
  K_h(x,y)-K_{h+w}(x,y)
     =\int \frac{D_h(w)-D_h^p(w)}{D_h(w)}\,d\mu .
$$
代入 (1) 得 (2)。这里只用新增场的一次系数非负，未对其直接写出纯二次的同阶上界。
