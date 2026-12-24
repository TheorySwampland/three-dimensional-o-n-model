# 平坦恢复要求真实切口的报告密度集中

**研究推导，待复核。** 三维最近邻零场铁磁 $O(N)$，$N=3,4$，周期磁化率端点 $\beta_*$。假设 W 和[局部恢复](../cascade/local.md)的可积二荷纪录、零余核，例如牛顿平台。用该文的正交分块 $A,B$、各取一根单位实轴 $X,Y$，$q_i=|P_A s_i|^2-\dim(A)/N$。令 $n=R^3,\ b=b_R,\ g=g_R,\ m=n b,\ \mathcal Y=n b^2$。

## 一次普通角转动

在固定实心盒的格点 $I$ 上给报告
$$
       O_i=\sqrt\lambda\,q_i+\xi_i,\qquad
                 \lambda=2\tau_R/\mathcal Y ,
$$
噪声为独立标准高斯。$\tau_R\downarrow0$ 依[局部恢复定理](../cascade/local.md#结论)取得足够慢，沿同一共同子列。取非负非零光滑磁窗 $f$，用 $M_X,M_Y$ 表[纵场记号](../longitudinal/variance.md#两个平方之差和两者之和)的定标实色磁窗 $X_{e_X}(f),X_{e_Y}(f)$，整体乘同一确定因子使方差为一。记
$$
      W=M_XM_Y,\qquad
      h_i(O)=\mathbb E[X_iY_iW\mid O],\qquad
      U_i(O)=\mathbb E[X_i M_X\mid O],\quad
      V_i(O)=\mathbb E[Y_i M_Y\mid O].
$$
则
$$
    \boxed{\qquad
      \frac{\tau_R}{n b^2}
            \sum_{i\in I}\mathbb E h_i(O)^2\longrightarrow\infty .
        \qquad}                                                      \tag{1}
$$
这份报告只读固定振幅，加在切口以前或以后并不改变密度公式。若 $f$ 支在盒外的正距离处，由[三点上界](../twoplane/regular.md#结论)有 $\mathbb E h_i\lesssim b$，故 (1) 迫使报告对该标记的似然比有很大的二次矩。取整个大窗时也可用[同窗上界](../elliptic/forecast/start.md#允许磁窗在盒内有正的底)。

取非负光滑非零 $v$ 紧支于盒内。按恢复定理，$Q_A(v)$ 或 $-Q_B(v)$ 至少有一个可在一半精度恢复，选择沿该列固定。记可恢复者在原自旋上的平滑磁平方逼近为 $P_R$，先选充分慢趋零的平滑半径。取
$$
     O'=(O+\xi')/\sqrt2,\qquad
     F(O')=\mathbb E[P_R\mid O'],\qquad
     D(O)=\mathbb E_{\xi'} F((O+\xi')/\sqrt2)
$$
其中 $\xi'$ 为新噪声。于是 $\mathbb E(D(O)-P_R)^2\to0$。且
$$
               \mathbb E|\nabla D(O)|^2
                    \le\mathbb E(F(O')-P_R)^2\to0 .                 \tag{2}
$$
这是[平坦估计](../cascade/flat.md#高斯正交展开)的一阶情形。固定自旋和 $O$，对 $\xi'$ 的坐标作分部积分，$\partial_i D$ 就是 $F(O')-P_R$ 在 $\xi'_i$ 上的投影系数。用正交性便得。两份函数都逐坐标递增。确实磁平方逼近的角均值按所选符号递增，给定 $O'$ 后振幅律仍满足格条件，由[恢复证明](../cascade/local.md#一座固定盒中的确定分割)，故 $F$ 递增，再平均新噪声即可。

在 $W D(O)$ 上作共同角转动，将 $X$ 送到 $Y$、$Y$ 送到 $-X$。$q_i$ 的导数为 $2X_iY_i$，于是
$$
     2\sqrt\lambda\,\mathbb E\sum_i \partial_i D(O) h_i(O)
            =\mathbb E[D(O)(M_X^2-M_Y^2)]\longrightarrow c>0 .       \tag{3}
$$
的确由普通磁矩界可以用 $P_R$ 代替 $D$，高斯缩并后无论选择哪一块，右边都为 $2\int v(G*f)^2/(f,f)_G$。在所给规范下只取每块一根实轴，故不再乘块维数。对 (3) 用 Cauchy 和 (2) 即得 (1)。

## 在桥的哪一段改变读数

给同一对磁端 $f,f$ 开一条普通桥，以 $\mathbb E M_X^2=1$ 归一。记其总时间为 $T$，在 $1-T$ 上的余图抽第一块平方振幅 $r$。沿桥把前缀实际时间 $T(s)$ 逐渐归入第一块，后缀归第二块，用同一份噪声
$$
       O(s)=\sqrt\lambda\,[r+T(s)-\dim(A)/N]+\xi
                         \qquad\text{只读 }I .
$$
写 $i(s)$ 为当前格点。两端报告各是原报告分别按 $M_Y^2$ 与 $M_X^2$ 倾斜，[公共染色 (2)](../traceaxis/color.md#一份公共的底层测度)。对任意非负可测 $\psi$，
$$
      \boxed{\qquad
        \mathbb E_{\rm bridge}\int_{i(s)=i}\psi(O(s))\,ds
                         =2\mathbb E[\psi(O)h_i(O)] .
              \qquad}                                               \tag{4}
$$
在一次实际停留时间内切开，从第一根磁腿到切口和从切口到第二根磁腿成为两条不同色的指定路径。按[真实时间切分](../traceaxis/active.md#普通链的绝对时间)，切口的两根实轴各应带 $\sqrt2$，此处 $X_i,Y_i$ 用单位球面坐标，故多出因子二。按上面的公共染色，两段归入两块后恰好读 $r+T(s)$。这就得到 (4)，也给 $h_i\ge0$。所有公式可先在有限偶周期图使用，再对固定 $R$ 逼近全格所需精度，无须给整条无穷图步列定义后验。

$D(O(s))$ 随时刻非降，且全部增量的一次均值由 (3)–(4) 趋向 $c$。任给固定 $K<\infty$，
$$
   \boxed{\qquad
     \mathbb E_{\rm bridge}
          \int_{\substack{i(s)\in I\\h_{i(s)}(O(s))\le K b/\sqrt{\tau_R}}}
                           d D(O(s))\longrightarrow0 .
              \qquad}                                               \tag{5}
$$
用 (4)，这部分至多
$2\sqrt\lambda(K b/\sqrt{\tau_R}) |I|^{1/2}
   (\mathbb E|\nabla D|^2)^{1/2}=o(1)$。它说的是按**恢复函数的增量**计量，不能据此把增量换成均匀取点。与[按中间比例平移](../symmetric/channel.md#中间比例所需的重叠)不同，这里从起点到当前时刻的整段都已换色。

## 报告终时的弱磁腿

在同一报告上还有
$$
       \boxed{\qquad
        \frac{\tau_R}{n b^2}
                \sum_{i\in I}(\mathbb E U_i^2)(\mathbb E V_i^2)
                                    \longrightarrow\infty .
            \qquad}                                                 \tag{6}
$$
给定全部振幅，两块的普通腿均非负，第一块随振幅递增，第二块递减。给定报告仍有振幅格条件，故 $0\le h_i\le U_i V_i$。$U_i$ 随报告递增而 $V_i$ 递减。报告由有关联的振幅及独立高斯作共同递增映射得到，故 $\mathbb E h_i^2\le(\mathbb E U_i^2)(\mathbb E V_i^2)$。代入 (1) 即证。

特别若 $b/g$ 有正下界，则至少一根普通腿的终时后验二次矩除以 $g$，在某些位置上必须超过 $1/\sqrt{\tau_R}$ 的任意固定倍数。四分量平衡分块的两份二次矩相同。与[逐面直到读完自身的普通腿](../discovery/tilt/leg.md#结论)不同，这里的精度为确定值，并且使用整盒读完的资料。尚未获得这份终时二次矩的相应上界。
