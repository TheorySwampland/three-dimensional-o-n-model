# 一个保留全部临界磁矩的升温窗口

**研究推导，待复核。** 三维零场最近邻单位圆模型，$\beta_c=\beta_\chi$，一律取自由盒耗尽。本文不需要共形场、正边界一臂、热维数或 $\beta_\chi=\beta_{\rm ord}$。关键的临界输入是[两条远腿的双荷幂降](../../../ising-to-o-n/work/xy-cft/drift/cone.md)。

## 结论

记 $Z_x=e^{i\theta_x}$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，距离取最大范数，$R\ge2$，体元 $R^{-3}$。令
$$
 G(u-v)=\mathbb E_c Z_u\bar Z_v,\quad X_R=\sum_{v\in Q_R}G(v),
 \quad A_R=X_R/R^3,\quad z_R\asymp A_R^{-1/2},
 \qquad \Phi_R(f)=z_R R^{-3}\sum_x f(x/R)\cdot s_x .
$$
这里 $G$ 是点积，单色协方差为 $G/2$。两模型使用同一临界磁单位。设 $\beta_c/2\le b\le\beta_c$ 是齐次逆温，另一模型允许任意逐边耦合 $0\le J_e\le b$。在 $Q_{MR}$ 内部的边满足 $b-J_e\le\tau$，盒外没有小量要求。写
$$
             u_R=\tau X_R R^{-\epsilon}.
$$
存在与模型列无关的 $0<\epsilon<1$，使下列结论成立。

* 若 $F$ 是任意固定阶磁窗单项式，磁窗支在 $[-L,L]^3$ 内，幅度至多一，则对 $M\ge 4L+4$，
  $$
  \boxed{\quad
  |\mathbb E_b F(\Phi_R)-\mathbb E_J F(\Phi_R)|
       \le C_{F,L}\min\{1,\ M^{-1}+u_R M^{1-\epsilon}\}.
  \quad} \tag{1}
  $$
  常数只用磁阶和支撑、磁单位的比较常数。逐点逐颜色展开后在求和前取绝对值也成立。若所有磁腿换成 $z_R s^i_x$，只需点位在 $Q_{LR}$ 且两两间距至少 $\eta R$，常数可依赖 $\eta>0$。两种测试也可混合，此时只要求没有涂抹的点腿两两分离。
* 若 $\tau$ 控制整格，优化 $M$ 得
  $$
      |\mathbb E_b F-\mathbb E_J F|
       \le C_{F,L}\min\{1,\ u_R^{1/(2-\epsilon)}\}.                    \tag{2}
  $$
  特别取 $b=\beta_c$，在任何实际磁矩极限列上，$\tau_R=o(R^\epsilon/X_R)$ 的任意整空间升温都保留全部混合 Schwartz 矩及场律，无须再抽子列。若只在每个固定物理盒有这一小量，先固定 $M$ 后令 $M\to\infty$，结论相同。对齐次升温，原列上分离的非零磁协方差仍保证[单位电荷的非零单流 Ward 插入](../../../ising-to-o-n/work/ising-iii/current.md)，单流本身的收敛在该论证中允许再选。
* 在 $u_R=O(1)$ 时还有单独的保正结论。取 $b=\beta_c$，$\tau$ 控制整格。若 $x,y\in Q_{LR}$，$|x-y|\ge\eta R$ 且 $G(x-y)\ge c A_R$，则
  $$
       G_J(x,y)\ge c' A_R \exp(-C u_R).                               \tag{3}
  $$
  同样对任意非负有界磁窗的第一色二点适用，只要其临界归一读数至少为 $c>0$，此时右侧去掉 $A_R$。不要求 $\tau$ 对应的温度已知有何质量律。

式 (1) 中若 $b$ 本身在移动，仍然用**临界** $X_R$。故齐次族 $\beta_R(t)=\beta_c-tR^\epsilon/X_R$ 的磁矩在 $t\ge0$ 的每个紧段等度连续。固定临界磁列后再抽一次即可使整族在这些紧段上逐窗一致收敛。这里不保证实际出现形变，尤其不把该尺度当作正确的热单位。

## 多端路径上的删减

在有限自由图上取 $0\le J\le B$，令 $D$ 为若干带标签的单位正、负荷，$C_B(D)$ 为该角色的期望。只须处理平衡字。记 $\mu^B_{xy}$ 为从 $x$ 到 $y$ 的普通有向开迹测度，质量为 $G_B(x,y)$，按真空配分归一。置
$$
  l(\gamma)=1-\prod_{e\ {\rm steps\ of}\ \gamma} (J_e/B_e),\qquad
  L_{xy}=\int l(\gamma)\,d\mu^B_{xy} .
$$
步的乘积含重访，零权边可以删去。则
$$
 0\le C_B(D)-C_J(D)
 \le \sum_{i\in D_+,\,j\in D_-} L_{x_i x_j}\, C_B(D\setminus\{i,j\}).  \tag{4}
$$
第一式为 Ginibre。上界使用[指定全部步列的权 (3)](../../../ising-to-o-n/work/large-charge/twotrail.md#一条和两条开迹的权)。取齐所有开迹及配对，此时步因子外只余配对阶乘和 $Z(B(t))/Z(B)$ 的正平均，$B(t)_{xy}=B_{xy}\sqrt{t_x t_y}$，$0\le t_x\le1$。对任一边的对数导数为 $\sqrt{t_x t_y}G_{B(t)}(x,y)-G_B(x,y)\le0$。故改到 $J$ 每组步列至少保留 $\prod_\gamma(1-l(\gamma))$ 倍。损失至多按每条迹的 $l$ 相加。

对损失中的指定 $i,j$，可把该迹先抽走。确切地，固定其步列与 $t$ 后，余字的权是 $C_{B(t)}(D\setminus\{i,j\})$ 乘余外腿的各 $\sqrt{t_x}$。这是上述步列式只指定一条迹时同一配对计数 $m!/(m+h_x)!=\mathbb E_{h_x}t_x^m/h_x!$，余下 $2m$ 根半边包括所有未抽的外腿。去掉余腿点因子并由 Ginibre 还原 $B$，得 (4)。这一步允许标签重合，不必在先前任意删减过的图上证明镜面比较。

还有一个加强。若把 $C$ 换成全部有标签开迹的正测度，差取总变差范数，则至多为 (4) 右侧的两倍。事实上上面的损失界先控制正部，负部由总质量单调也受同一上界。因而允许插入任意模至多一、只读这些开迹的函数，不含余下的真空圈。该结论本身没有给无界线积分的一致可积性。

## 一条迹在远面和内盒的费用

现在取 $B=b$。先在有限盒计算再送自由耗尽。普通桥取到全格的理由也可直接如下。若两端固定，碰到以原点为心、半径 $h$ 的远面，按[单访恒等式](../../../ising-to-o-n/work/switch/visit/ordinary.md)及临界增边上界，质量至多
$$
 \sum_{w\in\partial Q_h}H_{xy}(w)=O(h^{-\sigma}),\qquad
 H_{xy}(w)=\mathbb E_c Z_x Z_y\bar Z_w^2
 \le C(1+\min\{|x-w|,|y-w|\})^{-\sigma}G(x-w)G(y-w),                   \tag{5}
$$
其中 $\sigma>0$ 取自[全方向幂降 (1)](../../../ising-to-o-n/work/xy-cft/drift/cone.md)，用了 $G(v)\lesssim(1+|v|)^{-1}$。固定盒内平均步数由[重复访问 (6)](../../../ising-to-o-n/work/large-charge/twotrail.md#单点次数与访问概率)有限，单条有限步列的真空比是有限改动下的局部读数。由此不同自由耗尽给相同的步列极限。这里只用边耦合 $\le\beta_c$，亦适用于 $J$。多迹的紧性同理由 (4) 证明中指定一条迹的估计给出。

令 $x,y\in Q_{LR}$。凡走出 $Q_{MR}$ 的迹必碰六个整数坐标面之一。关于该面对称耗尽，用[镜面命中比较 (2)](../../../ising-to-o-n/work/xy-cft/drift/image.md#不损失的方向)，单面费用至多 $G_b(x-\vartheta y)$，$\vartheta$ 为该面反射。其证明只用给定镜面的条件独立及空轴预测，适用于每个齐次 $b$。以临界二点放大，再用[滑动红外 (1)](../../../ising-to-o-n/work/infrared/scale.md#结论与临界点)，即
$$
         X_s\lesssim(s/R)^2 X_R,\qquad
         G(v)\lesssim X_R/(R^2 s)
             \quad (s=|v|\ge R),
$$
得到六面总费用 $\lesssim A_R/M$。

留盒迹按每步至多 $2\tau/\beta_c$ 支付。步数的积分由重复访问 (6) 及 $H$ 的 Ginibre 单调性压住，于是
$$
              L_{xy}\lesssim A_R/M+\tau\sum_{w\in Q_{MR}} H_{xy}(w).
                                                                         \tag{6}
$$
后式允许 $y=x$。另对留盒步数本身也有右侧第二项除以 $\tau$ 的上界。

## 两端求和和换元

取 $0<\epsilon<\min(\sigma/3,1/3)$。对固定 $C_0$，
$$
 \sum_{|v|\le C_0R}(1+|v|)^{-\sigma}G(v)\lesssim_{C_0} X_R R^{-\epsilon}.
$$
半径 $R^{1/3}$ 内用 $X_{\lfloor R^{1/3}\rfloor}\lesssim R^{2/3}$ 和 $X_R\gtrsim R$，以外直接取权的上界。若 $|x-y|\ge\eta R$，将 $w$ 按较近端分组，另一端 $G$ 至多 $C_\eta A_R$。由 (5)，在 $|w|\lesssim_L R$ 的和至多 $C_{\eta,L} A_R X_R R^{-\epsilon}$。若至少一端用体元涂抹，则去掉分离限制。确实可把最小距离的衰减改成两端权之和，先对涂抹端求和给 $C A_R$ 或 $C A_R R^{-\epsilon}$，再对 $w$ 求和给互补的 $C X_R R^{-\epsilon}$ 或 $C X_R$。

外部半径 $l\ge (2L+2)R$ 的二进壳用滑动红外和 (5)，每壳至多
$$
          C l^{3-\sigma}\left(\frac{X_R}{R^2 l}\right)^2
      \le C A_R X_R R^{-\epsilon}(l/R)^{1-\epsilon}.
$$
求和到 $MR$，代入 (6) 即得所需两端界。对 (4) 中其余标签用[磁配对上界](../../../ising-to-o-n/work/os/cluster.md)，每对的涂抹或分离费用至多 $C_{\eta,L} A_R$。展开任意颜色至单位荷角色，乘回 $z_R$ 得 (1)。整体有界性直接用磁配对。若 $0<u_R\le1$，取 $M=(4L+4)u_R^{-1/(2-\epsilon)}$，得到 (2)。

对 (3)，先固定充分大的 $M=M(c,L)$，则留盒路径质量至少 $c A_R/2$。若 $\tau\le\beta_c/2$，留盒每条长 $n$ 的路径权至少保留 $\exp(-2n\tau/\beta_c)$ 倍，用上述步数积分和 Jensen 即得。这里取 $R$ 足够大且 $u_R$ 有界，故 $\tau\lesssim R^\epsilon/X_R\to0$。非负窗版本先按两端权求和，再在这一正测度上作同一个 Jensen。

最后，所有逐边减弱图的单位物理盒磁窗矩均由临界磁配对控制。按[场律紧性](../../../ising-to-o-n/work/os/field.md)的单位盒求和、Hermite 基紧性及矩确定性，得到开头的 Schwartz 结论。对等度连续族先用 (2) 于两个移动的齐次逆温，再在可数稠密窗及有理参数上对角选择即可。
