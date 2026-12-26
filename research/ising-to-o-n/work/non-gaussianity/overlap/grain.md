# 双臂两个真实磁终端的一致乘积检验

**研究推导，待复核。** 取[宽纪录饱和](../frame/saturation.md#只用宽纪录的必要条件)所用子列。三维零场最近邻单位球面、固定有限整数 $N\ge3$，在偶周期磁化率端点取原温度的周期热力学极限，假设 W，内端 $3/2<\rho<2$ 的宽纪录及[双弱端放大](../frame/zoom.md#结论)以后的直连稀疏。放大时先有光滑磁窗的乘积公式。以下保留两枚终端各自的任意格点权。

## 结论

用 $d\ell=r^{-3}$ 乘格点计数，格点内坐标为 $y_i=(i-o)/r$，写 $g=g_r,\ b=b_r$。取固定紧盒上的任意实格点表 $f,h$，模至多一。记
$$
 \begin{gathered}
    L_r(f)=\int f\,d\ell,\qquad z_f=\int f(k)z_k\,d\ell(k)/\sqrt g,\qquad
    z=s^1+\mathrm i s^2,\qquad
    M(f,h)=\tfrac12\langle z_w z_{w'}\bar z_f\bar z_h\rangle .
 \end{gathered}
$$
$m$ 为放大后的双臂真实单位。则
$$
       \boxed{\qquad
       \sup_{f,h}\left|\frac{M(f,h)}m-L_r(f)L_r(h)\right|\to0 .
       \qquad}                                                       \tag{1}
$$
两表可以振荡到格点尺度。这里检验的是两个终端权的乘积。若两外点不同，读数对分派给两条臂的两种编号取平均。

另有带一次实际标记的式子。对[三枚真点](../frame/tiling.md#三枚真点)的 $X_{ik}^{\,j}$，$i,j,k$ 依次在互有正距的固定紧盒 $I,J,K$，有
$$
 \boxed{\quad
  \int_I\sup_{f,h}
   \left|\int_{J\times K}
       [X_{ik}^{\,j}-4\alpha G_{ik}]f(k)h(j)\,d\ell(j)d\ell(k)
      \right|d\ell(i)\to0 .
      \quad}                                                        \tag{2}
$$
$G_{ik}=G(y_i-y_k)$，$\alpha=1/2$。这个上确界还能逐个 $i$ 选取。将 $X_{ik}^{\,j}$ 换成直连桥末图的 $P_i(j,k)$、$4\alpha G_{ik}$ 换成 $4\alpha G_{jk}$ 也成立。

## 直连末图在弱星零窗上的方差

先读 $P_i$。沿用 $A_i$、直连桥按 $T_i$ 取样的概率 $\nu_i$，以 $q$ 表该桥的末图。有
$$
 \begin{aligned}
  P_i(j,k)&= A_i\int V_q(j,k)/g\,d\nu_i ,\\
  B_i(f,h)&=\iint P_i(j,k)f(j)h(k)d\ell(j)d\ell(k)
                         = A_i\int\langle Z_f Z_h\rangle_q\,d\nu_i ,
 \end{aligned}
$$
$Z=\sqrt2 s^3$，格点磁窗单位同上。取一列 $i$，满足 $A_i\to4\alpha$ 及[直连末图 (1)](../frame/direct.md#结论)的固定光滑窗误差趋零。只需可数稠密表及下文的包络。$B_i$ 为正半定二次型，固定光滑窗对有 $B_i(f,h)\to4\alpha G(f,h)$。

令 $\eta$ 为远离 $I$ 支撑在固定紧集、模一致有界的任意格点表，可依赖 $i$。把密度按格胞作常值延拓。若 $\eta$ 弱星趋零，则
$$
                  B_i(\eta,\eta)\longrightarrow0 .                 \tag{3}
$$
事实上 $V(\eta,\eta)\to0$。分离位置用磁二点的一致收敛，近位置用[普通增长](../twoplane/regular.md#结论)的局部可积包络，也可先以正大窗去近点。固定 $i$ 的第三色有精确式
$$
  A_i\int\langle e^{t Z_\eta}\rangle_q\,d\nu_i
        =\frac{\langle z_w z_{w'}\bar z_i^2 e^{t Z_\eta}\rangle}{m b}.
                                                                    \tag{4}
$$
第三色端只能相互连接。右侧乘 $e^{-t^2 V(\eta,\eta)/2}$ 后的聚点次数至多四。这一步对变动窗同样成立。用固定光滑正窗支配绝对值，取第一色及第三色的共同有限维源，在加入第一色包络的开锥用[固定腿的次数证明](../frame/direct.md#子窗逐格读一次导数)。原图的变动磁矩仍有高斯极限，只需协方差取聚点，因大窗亏损控制逐份磁配对。由[一处真点的界](../frame/direct.md#一枚格点上的统一界)各系数及紧集上一致有界，极化后可取到纯第三色源。

所以对 $V(\eta,\eta)\to v$，(4) 的六次系数的上极限至多 $C(v+v^2+v^3)$，常数只须固定支撑和密度包络。用左侧的真实概率取六次矩控制二次矩，得 (3)。若 $\eta$ 弱星趋于某个有界密度，则用同一包络内的光滑窗在二次均值逼近该密度。差窗的 $v$ 可任意小，由上述六次界再用 $B_i$ 的 Cauchy 不等式即可逼近双线性项。光滑逼近只要用预取的可数稠密表。

因此在任意两份格点窗分别弱星收敛的子列上，$B_i$ 收敛到极限窗的 $4\alpha G$。若 (2) 的 $P_i$ 版本不成立，可先由三枚真点的分离上界，在一批正体积的 $i$ 上选出违例格点表，再取上述好点列及两份表的弱星聚点，矛盾。

## 从末图到接入臂

记 $\Pi(k,j)$ 为弱点 $w,w'$ 分别到真点 $k,j$ 的同表指定两臂。由[三点相容性 (8)–(9)](../frame/tiling.md#同一处的两个比值)有
$$
 X_{ik}^{\,j}
     =\frac{2}{m b g}\left[\int T_i^1\,d\Pi(k,j)
                              +\int T_i^2\,d\Pi(j,k)\right]
     \simeq \frac{G_{ik}}{G_{jk}}P_i(j,k) ,                         \tag{5}
$$
其中 $\simeq$ 表按 $d\ell(i)d\ell(j)d\ell(k)$ 的绝对误差积分趋零。在分离盒上，连续比值可用有限个分离变量乘积的和一致逼近，故 (2) 的 $P_i$ 版本给出 (2)。同样可以对被积式再乘三位置的任意固定连续函数。

## 收回实际终端

取两枚非负光滑磁窗 $\psi,l$，支撑有正距，$\int l=1$。在[终点壳的有限测度](shell.md#把真实终点留在测度中)
$$
        \mathbb E_r=\frac1{2m}\big[
               \Pi(\psi,l)\big|_{\rm 第一臂}
                    +\Pi(l,\psi)\big|_{\rm 第二臂}\big]
$$
中保留两条臂的终点 $k,j$，$k$ 为所选臂的终点。取[同一套壳](shell.md#终点附近的薄壳)的 $\varphi_s,\ I_s=\int\varphi_s G$ 和
$$
          Z_s=\frac1{\alpha I_s}
                  \int\varphi_s(y_i-y_k)\,\frac{T_i}{b}\,d\ell(i) .
$$
$T_i$ 在所选臂上读。此处 $C_i\to4\alpha$ 于局部一次绝对均值，所以该文证明中 $M=\int\psi$，与测度的极限总质量相同。取其所给一列 $s_a\downarrow0$，各壳都离 $l$ 的支撑有正距。令 $\overline Z_n=n^{-1}\sum_{a=1}^n Z_{s_a}$，得
$$
                 \lim_{n\to\infty}\limsup_r
                    \mathbb E_r(\overline Z_n-1)^2=0 .             \tag{6}
$$
此式允许额外乘任意模至多一的两终点联合测试来撤去壳。

固定 $s$。直接用 (5) 左式并取 $|f|,|h|\le1$，
$$
 \begin{aligned}
   \mathbb E_r[Z_s f(k)h(j)]
    &=\frac{1}{4\alpha I_s}
      \iiint X_{ik}^{\,j}\varphi_s(y_i-y_k)\psi(y_k)l(y_j)
                      f(k)h(j)\,d\ell(i)d\ell(j)d\ell(k)\\
    &= L_r(\psi f)L_r(lh)+o(1).
 \end{aligned}                                                      \tag{7}
$$
第二行用 (2)，固定壳有正的内外半径，可作有限个分离盒的覆盖与连续分割。在 $i$ 上积分后 $G_{ik}\varphi_s(y_i-y_k)$ 的格点和一致趋于 $I_s$，误差对 $f,h$ 一致。先固定 $n$ 对 (7) 取平均，再按 (6) 撤去 $\overline Z_n$，得到
$$
         M(\psi f,lh)/m=L_r(\psi f)L_r(lh)+o(1).
$$
任意两座分离盒可用上述正窗覆盖，并在盒内除掉相应正密度。最后将给定紧盒分成固定网格，先在不相邻的小盒上求和。相邻小盒的贡献至多为常数乘网宽的三次方，由[双弱端的逐点界](../frame/zoom.md#在共同的-lebesgue-点放大)中 $\langle z_w z_{w'}\bar z_j\bar z_k\rangle\lesssim m g$ 及两团比较，包含同格点。送网宽趋零即得 (1)。
