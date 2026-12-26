# 镜面两臂及指定一条臂的平均占据

**研究推导，待复核。** 沿用[单份镜面折叠](reflection.md)的图、镜面 $S$、一侧 $H$ 及 $\alpha,\eta$。写 $x'=\vartheta x$，$Z_f=\sum_a f_a z_a$。以下各测度均按无源配分归一。对 $a,b,i\in H$，在 $z_a\bar z_{b'}$ 的展开里两枚 $\alpha$ 端同为正，各有一条通到镜面的臂。写
$$
                 J_{a|b}(i)=\int T_i^{(a)}\,d\mathcal M_{a,b'} ,
$$
只记从 $a$ 出发那一条臂占有的[配对份额](../../sector/residue/fold-moment.md#共同实现)。总质量为 $G_{a,b'}$。也允许 $b=s\in S$，此时只剩 $a$ 的一条臂。另有从 $a$ 至 $b$、在 $H$ 内直接相连的读数
$$
                   D_{ab}=G_{ab}-G_{a,b'}=E K_{ab},
$$
其中 $K$ 是在零场先披露所有触面路径后的随机有向核。

## 有限图的式子

对 $a,b\in H$，有
$$
 \boxed{\begin{aligned}
 4 J_{a|b}(i)
   &=\left\langle z_a(\bar z_b+\bar z_{b'})
                       (z_{i'}\bar z_i-z_i\bar z_{i'})\right\rangle
                        - E[K_{ai}K_{ib}].
 \end{aligned}}                                                    \tag{1}
$$
对 $s\in S$，有
$$
    J_{a|s}(i)=\langle \sin(\theta_a-\theta_s)
                                \sin(\theta_i-\theta_{i'})\rangle .
                                                                    \tag{2}
$$
这些式子保留每条臂的终点标签，不需要预设它在镜面上的到达位置。

在 $i$ 增一对红色标记，自环位于 $a$ 的臂上时正给 $J_{a|b}(i)$，见[标号插入](../../sector/residue/fold-moment.md#标号插入)。剪开标记，就得到一条指定的 $a\to i$ 直连段，另外的 $i$ 端及 $b$ 端各通向镜面。四标签的 $\eta$ 符号为 $a$ 正、$b$ 负、两枚 $i$ 合计零。改变 $\alpha$ 符号，只要直连两端仍异号，质量不变；还可交换 $i$ 两标签在 $\alpha$ 上的角色。类似地一条指定的 $b,i$ 间直连、另两端通面给 $J_{b|a}(i)$，这里也可整体反向 $\eta$。$U$ 记全到面的质量，$V$ 记只有 $a,b$ 直连的质量。按[四标记的反向](reflection.md#四枚标签)分类，
$$
 \begin{aligned}
  \langle z_a\bar z_{b'} z_i\bar z_{i'}\rangle &= U,\\
  \langle z_a\bar z_{b'} z_{i'}\bar z_i\rangle
                &=U+2J_{a|b}(i)+2J_{b|a}(i)+E[K_{ai}K_{ib}],\\
  \langle z_a\bar z_b z_{i'}\bar z_i\rangle &= U+V+2J_{a|b}(i),\\
  \langle z_a\bar z_b z_i\bar z_{i'}\rangle &= U+V+2J_{b|a}(i).
 \end{aligned}
$$
第二行最后一项是两对均直连，按披露后的半径和荷计算。组合即得 (1)。若 $b=s\in S$，只剩三枚内部标签。第一行仍是全到面，第二行仅比它多出两种 $a,i$ 标签组合的直连，故得 (2)。

还有不需要把 $i,i'$ 分开的上界
$$
 \begin{aligned}
      0\le 2J_{a|b}(i)&\le G_{ai}G_{b,i'}+G_{a,i'}G_{bi},\\
      0\le 2J_{a|s}(i)&\le(G_{ai}+G_{a,i'})G_{is}.
 \end{aligned}                                                       \tag{3}
$$
事实上第二行四点与第一行四点之差由[四个外腿的定向数比较](../../switch/identity.md#四个外腿)至多为 $\langle z_a z_{b'}\bar z_i\bar z_{i'}\rangle$，再用复 Wick。此处“第二行”与“第一行”指 (1) 证明中的展开。取 $b'=s$ 有同样比较。

## 无接触的 Wick 极限

在[镜面折叠的子列](reflection.md#先折叠后删圈)上取固定有界连续紧支测试 $f,g,w$，变量在闭半空间，原格求和只取 $H$。记
$$
      \mathcal B(u,v)=g_\infty(u-\vartheta v),\qquad
               \mathcal D(u,v)=g_\infty(u-v)-\mathcal B(u,v).
$$
以下测试作为乘算子时用同一字母。则
$$
  \boxed{\quad
     \frac1{R^3 X_R^2}
       \sum_{a,b,i\in H} f_a g_b w_i J_{a|b}(i)
       \ \longrightarrow\
                \tfrac12\langle f,\mathcal D w\mathcal B g\rangle .
    \quad}                                                         \tag{4}
$$
另外对 $s_R\in S$，$s_R/R\to s$，有
$$
  \boxed{\quad
     \frac1{X_R^2}\sum_{a,i\in H}f_a w_i J_{a|s_R}(i)
       \ \longrightarrow\
              \tfrac12\int(\mathcal D f)(u) w(u) g_\infty(u-s)\,du .
    \quad}                                                         \tag{5}
$$
若没有预先取定有序路径的全格极限，均可对有限对称盒先取绝对误差的穷竭上极限。

先只取所有实际不同标签及其需要的镜像点至少相距 $\delta R$ 的部分。在 (1) 第一项逐对用[四点的分离收敛](../../ward/flux/chart.md)，配对到 $i,i'$ 的两腿项相消，剩余为
$$
             D_{ai}(G_{bi}+G_{b,i'}).
$$
在近对处原差也由 (3) 的同一四腿比较控制，两行和之差及每一行的绝对值均至多为 $G_{ai}G_{b,i'}+G_{a,i'}G_{bi}$。因而无需在被积式中保留 $G_{i,i'}$。有一对 $a,b,i$ 或相应镜像靠近时，先积一根受限腿，至多付 $C X_{\lceil3\delta R\rceil}$，另一腿付 $C X_R$。若是某一枚与它自己的镜像靠近，就先固定该枚在厚 $O(\delta R)$ 的薄带，再积其它两根，每根付 $C X_R$。故都可用无接触条件去掉。

(1) 的最后一项直接用[初始行 (5)](reflection.md#初始行)及转置同律，对 $i$ 以 Cauchy 换成 $D_{ai}D_{ib}$ 的同一窗平均。相减剩 $2D_{ai}G_{b,i'}$，给 (4)。在 (2) 同样展开后为 $\tfrac12 D_{ai}G_{is_R}$，若 $i$ 接近固定的 $s_R$ 仍用行和；若 $i$ 接近镜面但与 $s_R$ 有固定正间隙，直接用薄带体积。若 $a$ 接近固定位置或镜面，则先固定 $i$，在 $a$ 的薄集上用行和的一致可积性，再积 $G_{is_R}$。由 (3) 第二行可去掉这些限制，得到 (5)。

(4)–(5) 只给各自开迹的平均占据。就算它们的平滑密度在面前趋零，几何上每一条臂仍须实际抵达原格镜面。
