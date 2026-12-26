# 全部有限分量在可积二荷纪录上没有余张量

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。假设 W，取[可积二荷纪录](../frequency/residual.md#等式)上任一磁链共同子列。则在其联合极限律中，
$$
 \boxed{\qquad
      D_T=\frac{\alpha}{2}{:X^\top T X:}
         \quad(T=T^\top,\ \operatorname{tr}T=0),\qquad
              E=0,\qquad K=2\alpha^2 G^2 .
       \qquad}                                                       \tag{1}
$$
磁核 $G$ 允许任意正 Yukawa 混合。不要求谱总质量有限，也不要求格点 $b_R/g_R$ 有正下界。若 $G(e_1)=K(e_1)=1$，则 $\alpha=1/\sqrt2$。这仍是 W 下的必要结论，未证明有可积二荷纪录，也未排除 W。

方法是用[局部高阶恢复](recover.md)只凭负侧的平面外真坐标读到平面磁平方。在该侧只压低磁场，余项不动。对正侧的两枚二荷用[条件判别式](satellite.md)，其中随机的磁二点无需集中。利用其非负性，一阶矩付靠墙生存代价，高阶矩只付真面磁预测。

## 压低平面磁场

固定坐标面 $x_1=0$，镜射为 $\theta$。选两根实色 $Y,Z$，$A$ 是其生成的平面。沿用[两组近点的记号](satellite.md#条件判别式)
$$
     P=(Y+\mathrm i Z)/\sqrt2,\qquad D=\alpha{:P^2:}+\mathcal E,\qquad
     Q_A=\tfrac\alpha2({:Y^2:}+{:Z^2:}),\qquad
     K_0=K-2\alpha^2G^2 .
$$
$\mathcal E$ 为平面复二荷的余项，核为 $K_0$。对任意非负光滑紧支势 $v$，支在严格负侧，置
$$
     F=\frac{e^{-Q_A(v)}}{\mathbb E e^{-Q_A(v)}},\qquad
     H_v=G-\alpha G\sqrt v(I+\alpha\sqrt v G\sqrt v)^{-1}\sqrt vG .
$$
$F$ 有任意固定正次矩。按 $F$ 换权后，$Y,Z$ 仍为独立中心高斯，协方差为 $H_v$，整组余项保留原律且仍与磁场独立。这是[磁平方的负势](cool.md#在一块上加任意正的磁质量)所用的高斯计算，给定资料的实现本次用 (1) 所引的局部恢复。

给定严格正侧互异点 $x,y$，写 $h_x=G(x-\theta x)$，$G_{xy}=G(x-y)$。对任意 $p>2$ 令 $\eta=(p-2)/(p-1)$。有
$$
 \boxed{\quad
      0\le K_0(x-y)
           \le 4\alpha^2 H_v(x,y)^\eta
                   \big(G_{xy}+C_p\sqrt{h_xh_y}\big)^{2-\eta}.
       \quad}                                                       \tag{2}
$$
关键是 $C_p$ 不依赖 $v$，只要每一份先固定再取极限。

## 随机条件二点

取负开侧的一座紧盒，内部包含 $v$ 的支撑。$\mathcal C_R$ 为其中平面外真实坐标生成的资料，$H_R,K_R$ 分别是在此资料上对格点 $P(x)\overline{P(y)}, D(x)\overline{D(y)}$ 的条件期望。另记
$$
             M_R=\mu_R(P(x)\overline{P(y)})
$$
为给定整张真面后的正侧期望。连同下文所有固定窗取联合聚点，记前三者为 $H_*,K_*,M$。由[条件判别式 (1)](satellite.md#条件判别式)及其反射平方估计，
$$
        H_*\ge0,\qquad 0\le K_*\le4\alpha^2 H_*^2
                                                                    \tag{3}
$$
且上述三个读数都有一致二阶上界。

负侧的 $F$ 可由 $\mathcal C_R$ 内的有界连续局部测试逐次逼近。具体取[局部恢复 (1)](recover.md#结论)的有限多项式和固定窗，用负侧平面外真坐标作格点实现。每个固定窗中所用的磁平方先取固定平滑，再在极限中撤去。对指数先截断到任意固定上界。取可数批逼近，连同上述三个读数在原律下作联合抽取。固定截断下可在极限中按二阶范数改善逼近，最终放开截断仍有二阶收敛。因而 $F$ 属于这些可见极限读数产生的资料。塔式法则给
$$
                     H_*=\mathbb E[M\mid H_*,F] .                   \tag{4}
$$
确实给定真面及负侧时正侧预测仍为 $M_R$，可对 $H_R$ 和任意有限批可见读数的有界连续测试写出条件期望等式。取限后按测度延拓即可。一直在原律抽取，不需要真格点上未截断指数的估计。

有
$$
       \mathbb E[F H_*]=H_v(x,y),\qquad
       \mathbb E[F K_*]=2\alpha^2 H_v(x,y)^2+K_0(x-y).              \tag{5}
$$
对每一份可见格点测试，可先撤去正侧条件期望，再把两枚点换成小概率窗。误差在预测的二阶范数趋零，由[反射平方 (2)](satellite.md#条件判别式)及各自的分离四点连续性。于是限中配对和直接用连续场的配对相同。对 $F$ 的逼近放开，由二阶范数即可。最后小概率窗收缩到 $x,y$，用 $v$ 支撑与两点均有正距及高斯公式，得 (5)。

## 磁预测的高阶矩

由[真面条件高斯 (2)](../positive/mirror.md#给定截至一张平面的真自旋)，有
$$
     M=G_{xy}-G(x-\theta y)+m_x\overline{m_y}.
$$
其中 $m_x,m_y$ 为复磁场的真面预测，它们与负侧磁窗联合中心高斯，$\mathbb E|m_x|^2=h_x$。这里先平滑两点来用条件高斯。负侧磁窗给定真面后是相应镜像窗预测加独立的中心高斯噪声，故所述联合高斯性成立。再用分离四点反射平方撤去乘积平滑，用跨面磁二点撤去单点预测平滑。

在 $F$ 换权后，$m_x,m_y$ 仍为中心高斯，协方差矩阵只会按半正定序减小。事实上 $F$ 是联合高斯族中一份非负二次型取负号、中心化并指数归一所得。先用有限秩非负型，中心常数在归一时消去，完成平方即知。再用 $v$ 对应的 Hilbert–Schmidt 逼近和所有固定负剂量的矩即可。于是 (4) 与条件 Jensen 给出
$$
        (\mathbb E[F H_*^p])^{1/p}
             \le(\mathbb E[F |M|^p])^{1/p}
             \le G_{xy}+C_p\sqrt{h_x h_y} .
$$
这里也用了跨面协方差 $G(x-\theta y)\le\sqrt{h_x h_y}$。故用 $H_*\ge0$ 插值，
$$
       \mathbb E[F K_*]\le4\alpha^2\mathbb E[F H_*^2]
         \le4\alpha^2(\mathbb E[F H_*])^\eta
                     (\mathbb E[F H_*^p])^{(2-\eta)/p}.
$$
结合 (5) 及 $K_0\ge0$ 即证 (2)。

## 靠近一张墙

用[参考过程](../continuation/first.md#结论)的
$$
      \alpha\widehat G(\xi)=1/\psi(|\xi|^2),\qquad
                   \Phi(d)=1/\psi(d^{-2}).
$$
若 $G(x)\le C|x|^{-\rho}$ 于单位球，$1<\rho<3/2$，则
$$
              h_{\delta e_1}\lesssim \delta^{-\rho},\qquad
              \Phi(d)\lesssim d^{3-\rho}\qquad(0<\delta,d\le1).
                                                                    \tag{6}
$$
第二项由 $G(x)=|x|^{-1}\int e^{-m|x|}d\nu(m)$ 得到。确实 $\nu([0,M])\le \mathrm e G(1/M)/M\lesssim M^{\rho-1}$ 于 $M\ge1$。在
$\Phi(d)=C\alpha d^2\int (1+d^2m^2)^{-1}d\nu(m)$
中按 $1/d$ 和其后各二进档求和即可。

取 $x=\delta e_1$，固定严格正侧的非负光滑紧支窗 $w$。令 $d=2\delta$。按[单侧杀死率 (3)–(4)](../continuation/first.md#依赖距离的单侧杀死率)，可取负侧的光滑紧支势 $v_\delta\ge0$，使
$$
                  \int w(y) H_{v_\delta}(x,y)\,dy
                            \le C_w\sqrt{\Phi(2\delta)} .            \tag{7}
$$
具体把所引平面两侧互换，中心取零。在 $y_1\le-d,\ |y|\le2b_0$ 处使 $v_\delta\ge C/\Phi(d)$，截断到 $y_1<-d/2$ 即可，因为 $\Phi$ 递增。这里 $\alpha H_v$ 是势核 $\alpha G$ 增加杀死率 $v$ 后的势核，由预解式即得。常数 $C$ 可放大以适应同一杀死率的单位。

取 $p$ 足够大使 $3\eta>2\rho$。在 (2) 中对 $w$ 积分，因 $G_{xy},h_y$ 在所用区间有界，由 Hölder 及 (6)–(7) 得
$$
       \int w(y)K_0(\delta e_1-y)\,dy
           \le C_w\delta^{-\rho(2-\eta)/2}
                        \delta^{(3-\rho)\eta/2}
           =C_w\delta^{(3\eta-2\rho)/2}\longrightarrow0 .
$$
故 $K_0$ 在开半空间消失。用对称性和分离核连续性得全部正距离都消失。可积纪录上没有对角项，平面差的余项为零。由内部旋转和实线性即得 (1)。
