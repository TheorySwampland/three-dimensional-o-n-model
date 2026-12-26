# 饱和以后双臂的二访逐点取等

**研究推导，待复核。** 沿用[宽纪录饱和](../frame/saturation.md#只用宽纪录的必要条件)所取的子列。三维零场最近邻球面，固定有限整数 $N\ge3$，在偶周期磁化率端点取原温度周期热力学极限，假设 W 及[双弱端放大](../frame/zoom.md#结论)后的直连稀疏。内端二荷纪录只需 $3/2<\rho<2$。在两臂各一访和同臂有序二访中，逐格保留两处标记后都能取等。证明使用第二个真二荷的连续转角。

## 结论

取[两座分离盒](ordered.md#结论)内的格点 $i,j$，终窗 $f,l$ 为与两盒有正距的固定实光滑紧支内磁窗。取 $b=b_r,\ g=g_r,\ p_i(f)=V(i,f)/\sqrt g,\ c=G(y_i-y_j)$。写 $\Pi(f,l)$ 为从 $w$ 到 $f$ 及从 $w'$ 到 $l$ 的同表指定双臂测度，$T_i^a$ 是第 $a$ 条臂的真实时间，$T_{i\to j}^a$ 从外端读向内终窗。取积分为一的非负参考终窗 $f_0$，以 $m=\langle z_w z_{w'}\bar z_{f_0}^2\rangle/2$ 为两臂单位。记 $\simeq$ 是绝对误差按 $r^{-6}\sum_{i,j}$ 后趋零。则
$$
 \boxed{\begin{aligned}
   W_{ij}(f,l)&:=\frac{4}{mb^2}\left[
          \int T_{i\to j}^1\,d\Pi(f,l)+
          \int T_{i\to j}^2\,d\Pi(l,f)\right]
         \simeq 8\alpha^2 c\,p_j(f)\int l ,\\
   D_{ij}(f,l)&:=\frac{4}{mb^2}\left[
          \int T_i^1 T_j^2\,d\Pi(f,l)+
          \int T_i^2 T_j^1\,d\Pi(l,f)\right]
         \simeq 8\alpha^2 p_i(f)p_j(l) .
 \end{aligned}}                                                     \tag{1}
$$
这里 $\alpha=1/2$。两外端相同时可分别取两份相等的贡献，不同时识别的是所写的和。第一行在[同臂平均](center.md#结论)之后保留第二枚格点的绝对误差。第二行使[两个终窗的判别式 (1)](discriminant.md#两个终窗)取等，因而该处 $\beta_{ij}\simeq4\alpha$。

## 第二枚二荷的角度

先取 $f=l=f_0$，略去终窗参数。用[转角展开](ordered.md#旋转第二枚二荷)的符号，$X,Y,Z$ 是带 $\sqrt2$ 的前三个实色，
$$
 \begin{gathered}
  z=(X+\mathrm i Y)/\sqrt2,\qquad
  n=z+\theta^2\bar z+\mathrm i\sqrt2\,\theta Z,\qquad
  R=v+\theta^2 u+\mathrm i\sqrt2\,\theta y,\\
  E=\exp\{u z_f+v\bar z_f+yZ_f-(uv+y^2/2)V(f,f)\},\qquad
  M=\frac{\langle z_w z_{w'}\bar z_i^2 n_j^2 E\rangle}{m b^2},\\
  U=p_i u,\qquad P=p_j R,\qquad t=Uv .
 \end{gathered}
$$
取任一格点对列，在前述各次一次均值误差逐项趋零后取系数聚点，以下等式写在极限里。按[两点次数及紧集界](azimuth.md#逐点次数与符号)，$M$ 为总磁次数至多六的多项式。固定实 $\theta$ 时，$n$ 在[实锥](../../continuity/cone-source.md#实铁磁图)的闭边界。先作六次固定腿微分，再取边界和极限，故 $v$ 为纯虚、$y$ 为实数时，$M$ 关于 $u$ 在 $\Re u>0$ 无零点或恒零。这里可先给每处添加正的第一色，再让添加量趋零。$\theta$ 的次数至多四，故一次抽取足以处理所有角度。

定义实系数
$$
  e_{ij}=W_{ij}/p_j-8\alpha^2 c,\qquad
  d=D_{ij}/(p_i p_j)-8\alpha^2 .
$$
有
$$
 \boxed{\quad
    M=\alpha^2\big[(t+2)P+2cv+2\theta^2 U\big]^2
             +e_{ij}vP+\theta^2 e_{ji}Uv+\theta^2 d\,U P .
       \quad}                                                       \tag{2}
$$
为核对，按[两臂和直接接合 (4)–(7)](passive.md#把直接桥和两条接入臂分开)及[转角式 (1)、(5)](ordered.md#两枚弱端与一次实场平移)展开。直接桥同时读到两处的项消失。其余如下，已用 $A_i=C_i=4\alpha$ 和 $K=4\alpha^2G^2$，$C_i$ 依[调零公式](../frame/zero.md#单臂与双臂)已除以 $p_i$。

* 直接桥只经一处，另一处在新内桥上，给 $4\alpha^2(P^2+\theta^4 U^2)$。两处自成圈给 $4\alpha^2 c^2v^2$。
* 两臂各一处给 $\theta^2 D_{ij}u R$，同臂按两种次序给 $W_{ij}vR+\theta^2 W_{ji}uv$。此处每有一根外腿接到 $j$ 就出现一个 $\theta^2$，因为 $z\cdot n=\theta^2$，而 $\bar z\cdot n=1$。
* 一处在弱臂上、另一处在普通内桥上给 $4\alpha^2(tP^2+\theta^2 U tP)$。两处同在一条内桥上给 $4\alpha^2 c\,v t P$。两处在不同内桥上给 $\alpha^2 t^2 P^2$。

未接到固定腿的普通磁对已在所引各式中与高斯因子抵消。转角只改变与 $j$ 相接的内积。把三行相加即得 (2)。

## 扰动重根

固定非零实数 $T,L$ 和 $\theta>0$，令
$$
       u=\mathrm i s/p_i,\qquad v=\mathrm i T,\qquad
       y=\frac{L/p_j-T}{\sqrt2\,\theta},\qquad q=p_j/p_i .
$$
于是 $U=\mathrm i s,\ P=\mathrm i(L+\theta^2 q s)$。注意这里已先取格距极限。由 (2)，$M$ 是 $s$ 的实系数多项式。它在下半平面无根或恒零，由共轭知非零时所有根都实。令 $\theta\downarrow0$，局部一致极限为
$$
            -\alpha^2\big[(2-sT)L+2cT\big]^2-e_{ij}TL .
$$
此式为二次，故仍只有实根。于是 $e_{ij}TL\le0$，任改 $L$ 的符号即得 $e_{ij}=0$。交换两座盒，在同一格点对列上也有 $e_{ji}=0$。

现在 $M$ 只剩
$$
     -\alpha^2\big[(2-sT)(L+\theta^2 q s)+2cT+2\theta^2 s\big]^2
                   -\theta^2 d\,s(L+\theta^2 q s) .
$$
在 $\theta=0$ 有重根 $s_0=2/T+2c/L$。若 $d>0$ 取 $T=L=1$，若 $d<0$ 取 $T=1,L<-c$。两种情形都有 $d s_0 L>0$。因而对所有足够小的正 $\theta$，在 $s_0$ 的固定实邻域内 $M$ 严格为负。这与两枚实根收敛到 $s_0$ 矛盾。故 $d=0$，(2) 恰为平方。

给定分离盒上的各读数由[分离上界 (3)](pinned.md#两枚互离标签)一致控制，$p_i,p_j$ 有正底。故聚点结论给同终窗的 (1)，否则可在正体积违例集上取上述格点对列。不同终窗的第二行直接用[终窗秩一式](discriminant.md#两个终窗)。第一行先取非负非零 $l$，用[同臂分窗 (3)](shell.md#先分开同臂的终窗)把 $f$ 换为 $l$，再用 $l/\int l$ 的同终窗式及[双弱端质量](../frame/rare.md#接口)更换单位，最后对 $l$ 线性延拓。这证明了 (1)。
