# 同一方向的旋转谐波及其精确放大

**条件定理，研究推导待复核。** 使用[真实点词的配对](matrix.md#坐标和正核)。保留所有接触。对围绕时间轴同一方向的角谐波，主项消失后仍可读到固定幂次的非零矩阵元。这一结论包括任意固定次数，不以未证明的涨落上界为前提。

## 读数

写 $R_\theta$ 为保持时间方向、在横向平面逆时针转 $\theta$ 的旋转。复 Schwartz 一形式 $F$ 的角数为 $m\in\mathbb Z$ 意指
$$
                       R_\theta^*F=e^{im\theta}F .
$$
固定实 $x,y\in\mathbb R^2$，取 $\tau$ 为小实数。令 $g_\tau$ 是[轴上换图](matrix.md#主项与换图)中以 $\tau$ 代 $\delta=s^{-1/2}$ 的同一刚体映射，轴上间距 $d_\tau=\sqrt{d^2+\tau^2|x-y|^2}$。对角数 $m$ 的 $F$ 置
$$
          P_F(x,y)=
             \frac1{|m|!}\frac{d^{|m|}}{d\tau^{|m|}}
                       v_d(g_\tau^*F)\Big|_{\tau=0}.
                                                                    \tag{1}
$$
这里的 $v_d$ 是固定间隔的[临界两端场 (2)](matrix.md#坐标和正核)。取 $m=0$ 时 $P_F=v_d(F)$。若 $m>0$，则 $P_F$ 是两个复数
$$
                   x_+=x_1+i x_2,\qquad y_+=y_1+i y_2
$$
的齐次 $m$ 次多项式，允许恒零。负角数时换成 $x_-,y_-$，即复共轭坐标。

取任意有限个 $F_j$，角数 $m_j$ 全部非负或全部非正，可以含零。对 GG 及 XY 均有
$$
    \boxed{\quad
      \mathcal M_s\left(x,y\ ;\
                   \prod_j s^{|m_j|/2}Y(F_j)\right)
          \longrightarrow
                  e^{-\sigma^2|x-y|^2/2}\prod_j P_{F_j}(x,y).
      \quad}                                                       \tag{2}
$$
允许相同窗、支撑交叠及穿过点荷。原剂量、预先定标、极限次序都按[两套向量](coherent.md#向量及共同极限)。$\sigma^2=\alpha/d^2$。$x,y$ 在紧集上时一致收敛。若取相反角数混在一起，则以 $s^{|\sum_j m_j|/2}$ 乘**整个**乘积后极限为零，只要正负角数确实同时出现。这不提供更快放大的混合矩界。

## 不微分未知极限

令 $M=\sum_j m_j$，$r=|M|$。固定 $x,y,\delta$ 后，在轴上间隔 $d_\delta$ 的真实点表取多重线性型
$$
                B_{s,d_\delta}(H_1,\ldots,H_l)
                              =\mathbb E_{s;d_\delta}\prod_j Y(H_j).
$$
它对各槽的 Schwartz 有界族有共同界，见[主项 (3)–(4)](matrix.md#主项与换图)。依 (4)，去掉两点比后的目标值就是
$$
                  B_{s,d_\delta}(g_\delta^*F_1,\ldots,g_\delta^*F_l).
$$
展开时只对测试的刚体变换 $g_\tau^*F_j$ 作 Taylor 展开，令 $\tau$ 从零变到 $\delta$，**保持真实轴上间隔 $d_\delta$ 固定**。所有测试的各阶导数及所需余项在 $x,y$ 紧集上构成 Schwartz 有界族。每个 $q$ 次系数为 $x,y$ 的齐次 $q$ 次多项式，因为 $g_\tau$ 仅由 $\tau x,\tau y$ 确定。

对任一固定的轴上间隔，$B$ 在同时作 $R_\theta^*$ 时不变。又
$$
                  g_{\tau;R_\theta x,R_\theta y}
                              =R_\theta g_{\tau;x,y}R_\theta^{-1}.
$$
故所得 $q$ 次多项式在同时转动 $x,y$ 时乘以 $e^{i M\theta}$。换成 $x_\pm,y_\pm$ 坐标立即看到，$q<r$ 的项全为零，$q=r$ 的项在 $M>0$ 时只含正坐标，$M<0$ 时只含负坐标。此消去在每份真实轴上表就成立。余项由上述共同界是 $O(\delta^{r+1})$。因此除以 $\delta^r$ 后只需对固定阶 $r$ 的系数取极限。没有对带荷概率取剂量随 $s$ 发散的实指数估计。

把第 $r$ 阶系数中的每份 $B_{s,d_\delta}$ 按[真实流的主项](matrix.md#主项与换图)取极限，得到 $\prod_j v_d(g_\tau^*F_j)$ 的 $r$ 次系数。每个因子本身也满足相同的角选择，最低可能次数是 $|m_j|$。若角数同向，$\sum_j |m_j|=r$，故系数就是各最低次项之积。若有异向，$\sum_j|m_j|>r$，该系数为零。乘回镜像两点比的共同极限即得 (2)。同一证明给单个 $F$ 的 (1) 所述多项式结构。

## 第一角数

对任意正负一角数，(1) 是
$$
   P_F(x,y)=\sum_{j=1}^2
           \left[x_j\,v_d(\mathcal L_{X_j^-}F)
                         +y_j\,v_d(\mathcal L_{X_j^+}F)\right],
   \quad X_j^\pm(t,z)=\frac{e_j}2
                           \ \pm\frac{t e_j-z_j e_0}{d}.
                                                                    \tag{3}
$$
$\mathcal L_X$ 表沿速度场的 Lie 导数。该式直接由 $g_0$ 的无穷小平移和旋转给出。更一般地，若对任意光滑快降实窗取
$$
                   F^{\rm odd}=\tfrac12(F-R_\pi^*F),
$$
则 $\sqrt s\,\mathcal M_s(x,y;Y(F^{\rm odd}))$ 的极限也是高斯核乘 (3)，(3) 内可直接用 $F$。这是因为此时零阶被半周反号消去，一阶只读 $\pm1$ 角数，偶角数部分无贡献。

## 梯度读数

对紧支光滑标量 $\phi$，$Y(d\phi)$ 按[Ward 等式](../current/harmonic.md#结论)及[真面单位](../current/puncture.md#结论)逐份等于
$$
               (n/k)\,[\phi(c_x)-\phi(a_y)] .
$$
若 $\phi$ 有角数 $m>0$，在时间轴的横向 Taylor 展开最早出现 $z_+^m$，记其系数为 $\phi_m(t)$。则
$$
         P_{d\phi}(x,y)
                  =b[\phi_m(-d/2)x_+^m-\phi_m(d/2)y_+^m] .
$$
因此支在正时区的纯梯度只作用在右横向标签上。一般有旋窗在正时区也可同时含 $x_+,y_+$，不能用纯梯度公式代替。
