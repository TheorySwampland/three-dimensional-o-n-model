# 两个指定终点的乘积与三桥下界

[两尺度下界](../onset/ratio.md#结论)已排除本文三维应用中 $v=o(u^2)$ 的反设。保留下列独立的估计和原来的条件推论。

**研究推导，待复核。** 在[同一条内外桥](../newton/terminal.md)的末图中，若外二荷小，另外两臂的实际终点在不看第一条桥时近似独立。在给定第一条桥后，[双臂亲和度](affinity.md)却趋零。以下把[三桥估计](triangle.md)里用混合第三阶的条件去掉。在两尺度上只需 $v=o(u^2)$，没有对数损失。

## 有限图

用[三桥](triangle.md#有限图)的单位和窗 $w,F,W$，$N\ge2$，设
$$
 \begin{gathered}
    h=V(w,W),\quad f=V(w,F),\quad c=V(F,W),\quad g=V(F,F),\\
    A=R(w,W;w,W),\quad B_i=R(w,W;w,i),\quad H_j=R(w,W;W,j),\\
    M_{ij}=R(w,W;w,W;i,j),\qquad T_{ij}=R(w,W;w,i;W,j).
 \end{gathered}
$$
下标按实窗线性延拓，省去下标表示每枚都用 $F$。取 $h,f,c>0$，写
$$
            g'=g+fc/h,\qquad U=BH/h,\qquad \epsilon=Ag'/U .
$$
$A,B,H$ 均为正。确实可令各桥都沿一条正权重的路只用很短的时间，余表上仍保留全部原有连通分支。

则有绝对常数 $C$ 使
$$
 \boxed{\begin{aligned}
   &M\le C\sqrt{Ag'(Ag'+U)},\\
   &\sum_{i,j}F_iF_j\left| T_{ij}-B_i H_j/h\right|
                        \le C\sqrt{Ag'(Ag'+U)} .
 \end{aligned}}                                                     \tag{1}
$$
所以当 $\epsilon=o(1)$ 时，
$$
        T=(1+O(\sqrt\epsilon))U,\qquad
        M/T=O(\sqrt\epsilon).
$$
真实三条桥按质量 $T$ 归一，第二、三条分别从 $w,W$ 去 $F$，两枚有序终点的联合分布与
$$
                     (F_i B_i/B)\otimes(F_j H_j/H)
$$
相差 $O(\sqrt\epsilon)$ 总变差。右侧正是[两份起点数据](../newton/terminal.md#两个端点的归一读数)分别忘掉原桥后作乘积。这里不用同一份原桥作两次取样。

## 两种交叉配法的平方根

写
$$
      L_{ij}=\langle z_w z_j\bar z_W\bar z_i\rangle,\qquad
      L=\sum_{ij}F_i F_j L_{ij}\le 2h g+2fc=2hg'.
$$
上界用[四标签三角 (1)](../../large-charge/labelexchange.md#三角不等式)取空背景。另取背景 $+w,-W$ 和四标签 $+w,+j,-W,-i$。保留三个平方根的另一次排列，得
$$
     \left|\sqrt{h(2M_{ij}+4T_{ij})}-\sqrt{4B_iH_j}\right|
                             \le \sqrt{2A L_{ij}} .                  \tag{2}
$$
确实六点中 $j$ 接 $i$ 有两种配法，$j$ 接 $W$ 有四种。背景和标签均可用非负窗，见[带窗的极化](../reconnect/exchange.md#全体标号的齐次多仿式)。因此
$$
    \sum_{ij} F_i F_j
       \left(\sqrt{M_{ij}/2+T_{ij}}-\sqrt{B_iH_j/h}\right)^2
                       \le Ag'.
$$
以两平方根之和作 Cauchy，得
$$
   \sum_{ij} F_i F_j\left|M_{ij}/2+T_{ij}-B_iH_j/h\right|
                   \le \sqrt{Ag'}(2\sqrt U+\sqrt{Ag'}).
$$
故只剩 $M$ 的单独估计。

## 交错从第一根弱腿算起

用
$$
       P_a(s,t)=\langle z_w^a e^{s z_F+\bar z_{W+tF}}\rangle
             \qquad(a=1,2), \quad t\ge0.
$$
写 $D=R(w,F;w,F)$，$E=R(w,F;F,F)$，则
$$
 \begin{aligned}
    P_2(0,t)&=A+2Bt+Dt^2,\\
    P_1(0,t)&=h+ft,\qquad [s]P_1(s,t)=H+Lt+Et^2.
 \end{aligned}
$$
按[同终窗半正定亏损](../returnpath/cube.md#有限图)及[一访下界](../twoplane/weak.md#第二端放到固定倍数的大胞)，
$$
                  H\le hc,\qquad E\le f g,\qquad D h\le 2 B f .
$$
在相同 $t$ 下固定反号源，按[同号单腿比较](../nullcone/kernel.md#一根弱端以后的下界)有
$$
  [s^2]P_2(s,t)\ \le\
       \frac{P_2(0,t)}{2}
                \left(\frac{[s]P_1(s,t)}{P_1(0,t)}\right)^2 .
$$
具体地，先插一枚 $z_w$，按[两荷源稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)，再添一枚 $z_w$ 或 $z_F$ 都只会使添 $z_F$ 的导数比不增。取
$$
                        t=\frac{H}{h g'} .
$$
则 $ft\le h$，$D t\le2 B$，$Lt\le2H$，$Et^2\le H$，于是用所有系数非负得
$$
             [s^2t^2]P_2
                       \lesssim (A+B t)(g')^2 .
$$
这里把[两枚同号弱端](triangle.md#不能把余图的内窗方差任意放大)里原用的 $c$ 换成插入第一枚以后的 $H/h$，即使 $H\ll hc$ 也无损失。保留两枚 $w$ 都接 $W$ 的配法，在其余表 $p$ 上用单实色四阶矩下界，得
$$
         M^2\le A \int V_p(F,F)^2\,d\Pi_{wW,wW}
                      \le 6 A [s^2t^2]P_2
                      \lesssim A g'(Ag'+U).
$$
合并即得 (1)。同样取一般 $[s^kt^k]$ 和[全阶取根](triangle.md#一切阶数与对数费用)，得到
$$
                M\lesssim A g'(1+\log(1+1/\epsilon)).
                                                                       \tag{3}
$$
确实 $V_p(F,F)^k$ 在归一的两条桥下期望至多为
$C(1+1/\epsilon)(2k-1)!!(C g')^k$，因为 $P_2$ 的 $k$ 次导数比上界仍只用同一个一次导数比。

## 外端二荷小于磁比平方时

取[端点与两尺度窗](../newton/terminal.md#二荷比较的充分条件)。即三维零场最近邻球面，固定有限 $N\ge3$，在偶周期磁化率端点 $\beta_*$ 先取该温度的周期热力学极限，内端 $r$ 为 $3/2<\rho<3$ 的宽二荷纪录，外端只要求 $X_s\lesssim s^3g_s$ 且 $s/r$ 大于充分大常数。写 $u=g_s/g_r,v=b_s/b_r$。$w$ 是原点，$F,W$ 分别为内外均匀窗，除以 $\sqrt{g_r},\sqrt{g_s}$。于是
$$
     g'\asymp1,\quad c\asymp\sqrt u,\quad A\lesssim b_s,
                \quad B\gtrsim b_r\sqrt u .
$$
由[三次比较的证明](../returnpath/cube.md#有限图)，令
$q_2=R(F,W;F,W)/c^2$，有
$$
          \frac Hh\ge\frac{q_2 c}2,\qquad
                   q_2\ge \frac{c^2}{4 g V(W,W)}\gtrsim u .
$$
因而 $U\gtrsim b_r u q_2$，$\epsilon\lesssim v/(u q_2)\lesssim v/u^2$。若沿两尺度有 $v=o(u^2)$，上面的有序终点比较成立，并且结合[交错读取的上确界 (3)](affinity.md#三条共表的两条余臂)，在任一不预读两条余臂未来的规则下，令 $Z_p$ 为该文的条件终点误差、两行亲和度平方与相对质量损失之和，则
$$
       \mathbb E\sup_p Z_p\ \lesssim\
                 \epsilon(1+\log(1/\epsilon))^3 .                  \tag{4}
$$
先给出第一条 $w\to W$ 桥的全部资料，第二、三条可以按格点资料交错推进。这里把 (3) 代入 $M/T$ 即可。固定尺度的有限图式先在充分大的偶周期图上使用，若只以极限态定义右侧标量，路径结论按热力学上极限读。

同一结论给两条 $FW$ 共表上第一条在格点 $w$ 的实际停留。记 $T^1_w$ 为该停留，均用各表自身质量归一，按[实际切口](triangle.md#把三条桥读成一次标记)有
$$
     \frac{\mathbb E_{FW,FW}T^1_w}{\mathbb E_{FW}T^1_w}
          =\frac{T}{B q_2 c}
          =(1+O(\sqrt\epsilon))\frac{H}{h q_2 c}
          \ge \tfrac12-O(\sqrt\epsilon).
$$
以上均不要求 W，未证明第一条桥给出后两行有正的亲和度下界。无条件的乘积比较与条件分辨仍可同时成立。
