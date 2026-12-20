# 逐块读入正分解时的交换预测

## 一　条件余项

取紧致乘积空间上的对称正核 $C=C_I C_J$，$I,J$ 为两组互不相交的坐标，核均连续、逐项严格正、算子半正定。也允许 $J$ 空，此时余下空间为一点。对两个概率 $p,q$，令 $\Gamma$ 为[配平耦合](action.md#记号)，$\alpha_p,\alpha_q$ 为各自的配平测度。给 $C_I$ 一个正分解
$$
          C_I(x,y)=\int \psi_x(z)\psi_y(z)\,d\tau(z).
$$
这一节 $\psi_x$ 只用 $I$ 中的坐标。给定 $(X,Y)\sim\Gamma$，按被积权除以 $C_I(X,Y)$ 补入观测 $Z$。记
$$
 p_J^z=\operatorname{Law}(X_J\mid Z=z),\qquad
 q_J^z=\operatorname{Law}(Y_J\mid Z=z),\qquad
 \delta=S_C(p,q)-\mathbb E S_{C_J}(p_J^Z,q_J^Z).
$$
给定 $z$ 的余下两端正是 $C_J$ 的配平耦合，因为 $\Gamma$ 相对于两个分离的端测度的密度为 $C$，补入 $Z$ 后只留下 $C_J$ 和两个单侧因子。下面证明 $\delta\ge0$ 并估计它对本组交换差的控制。

设 $f_x,g_x$ 分别为 $C_I$ 的另外两种严格正分解，都用相同 $\tau$。只使用各自相对 $\psi_x$ 的比有统一正上下界的情形。则
$$
 \boxed{\quad
   \delta\ \ge\
     \mathbb E\left[\log\frac{f_X(Z)}{\psi_X(Z)}
                        +\log\frac{g_Y(Z)}{\psi_Y(Z)}\right].
 \quad}                                                             \tag{1}
$$
取 $f=g=\psi$ 即得非负性。

### 证明

以 $\gamma$ 记 $(X,Y,Z)$ 的真联合律，以
$$
    d\Lambda=C_J(x,y) f_x(z)g_y(z)\,d\alpha_p(x)d\alpha_q(y)d\tau(z)
$$
为比较测度。允许对非概率测度使用 $\int\log(d\gamma/d\Lambda)d\gamma$。把 $\Gamma$ 相对 $C\,d\alpha_p d\alpha_q$ 的熵写到新空间后，有
$$
   D(\gamma\Vert\Lambda)
       =S_C(p,q)-\mathbb E\left[
                \log(f_X(Z)/\psi_X(Z))+\log(g_Y(Z)/\psi_Y(Z))\right].
$$
另一方面置
$$
   w_p(z)=\iint C_J(x,x') f_x(z) f_{x'}(z)
                                      d\alpha_p(x)d\alpha_p(x')
$$
并对 $q,g$ 类似定义 $w_q$。两者相对 $\tau$ 的积分都是一。令 $d\eta_p^z=f_x(z)d\alpha_p(x)/\sqrt{w_p(z)}$，另一侧用 $g$ 同样定义。则 $C_J\,d\eta_p^z d\eta_p^z$ 为概率，$q$ 侧也如此。$\rho$ 表示 $Z$ 的真边缘，有
$$
 D(\gamma\Vert\Lambda)
   =\tfrac12[D(\rho\Vert w_p\tau)+D(\rho\Vert w_q\tau)]
            +\int D(\gamma_z\Vert C_J\,d\eta_p^z d\eta_q^z)\,d\rho(z).
$$
在末项中投影到 $J$ 坐标只会减小熵。投影后记两份 $\eta$ 为 $\bar\eta_p^z,\bar\eta_q^z$，对应的两个自耦合测度仍是概率。一般地，若 $K\,d\eta_i d\eta_i$ 是概率，$\pi_{ij}$ 是边缘 $r_i,r_j$ 的 $K$ 配平耦合，则
$$
      D(\pi_{12}\Vert K\,d\eta_1d\eta_2)
        =S_K(r_1,r_2)+\tfrac12
              \sum_{i=1,2}D(\pi_{ii}\Vert K\,d\eta_i d\eta_i).
$$
因为更换配平测度时只改两个单侧对数，边缘相同使它们相消。这就给出 (1)。以上有界紧空间的分解可直接用熵链式法则；下文用到的高斯特征的对数至多线性增长，实际观测是有界移位的高斯混合，也有相同可积性。

## 二　反对称插入

取实 $L^2(\tau)$ 上的有界斜自伴算子 $B$，假定对某些 $t_0>0,c<\infty$，在 $|t|\le t_0$ 时 $e^{tB}\psi_x$ 逐项正且
$$
 \left|\log\frac{(e^{tB}\psi_x)(z)}{\psi_x(z)}
                      -t\frac{(B\psi_x)(z)}{\psi_x(z)}\right|\le ct^2,
 \qquad \left|\frac{(B\psi_x)(z)}{\psi_x(z)}\right|\le c .
$$
由于 $e^{tB}$ 正交，取 $f_x=e^{tB}\psi_x,\ g_y=e^{-tB}\psi_y$ 满足 (1) 的分解条件。定义
$$
         D_B(x,y)=\frac{\langle B\psi_x,\psi_y\rangle}{C_I(x,y)}
                                =-D_B(y,x).
$$
把 (1) 右侧按真实的 $Z$ 条件律平均，得到
$$
              \delta\ge 2t\,\Gamma(D_B)-2ct^2 .
$$
用 $|\Gamma(D_B)|\le c$，在所给区间内取 $t$ 为 $\Gamma(D_B)$ 的一个固定小正倍数，得
$$
 \boxed{\quad |\Gamma(D_B)|^2
               \le C(c,t_0)\,[S_C(p,q)-\mathbb E S_{C_J}(p_J^Z,q_J^Z)] .
 \quad}                                                             \tag{2}
$$

### 球面上的测试

对真实球面层间核 $C_I=e^{\beta x_I\cdot y_I}$，取标准高斯参考律和
$$
                    \psi_x(z)=e^{\sqrt\beta x_I\cdot z-\beta|x_I|^2/2}.
$$
任取有界且紧支的实函数 $f,g$，由
$Bh=\langle f,h\rangle g-\langle g,h\rangle f$ 得到允许的算子，有限个这种算子的和也允许。事实上在共同紧集外特征不变，紧集上特征有统一正上下界，有限秩变动在一致范数下有界且二阶余项为 $O(t^2)$。当 $t$ 足够小时给出所需对数展开。

这些 $D_B$ 在全部连续反对称测试中一致稠密。确实 $\langle f,\psi_x\rangle$ 的闭线性张成含各固定 $z$ 的 $\psi_x(z)$，可用缩小到 $z$ 的球内高斯平均得到。球面乘积上 $|x_I|^2$ 固定，故包含全部线性指数的张成。它是分点含常数的代数，在连续函数中稠密。取两槽乘积后反对称化，再除以严格正的 $C_I$ 即可。这里只固定一个插入后使用 (2)，常数允许依赖选定的有限秩逼近。

## 三　对任意读入次序求和

把格点分为不交的固定大小窗口，允许留下一部分不读。对各窗口使用上面的高斯特征。每一步依照先前读数，才决定下一批未读格点 $I_a$ 和该组的 $B_a$，要求 (2) 的常数一致有界。记 $\mathcal F_a$ 为截至该步读到的中间变量生成的事件域。则有
$$
 \boxed{\quad
   \sum_a\mathbb E\left|
      \mathbb E[D_{B_a}(X_{I_a},Y_{I_a})\mid\mathcal F_{a-1}]
                \right|^2
           \le C S_C(p,q).
 \quad}                                                             \tag{3}
$$
理由是给定先前读数后，余下两端仍是相应剩余乘积核的配平耦合。对此条件耦合使用 (2)，再取平均，右端逐步相消，剩余代价非负。若提前停止，可把此后的各项都取为零。

对真实柱的第 $j$ 步，右端为 $C s_j$。若中心异常，这个估计在[共用层距](window.md#二所有长度共用同一批层距)上对任何读入次序都给出 $C\epsilon(R_j-V_0)$ 的上界，因为 $s_j\le\Delta_j$。与[和的线性观测](current.md)相比，(3) 可以使用稠密类的反对称插入，也可令下一窗口的位置随先前读数变化。这里的预测只针对尚未测量的窗口，不能直接把所有窗口的读数都给定后再对同一批窗口求和。当前尚未将这一条件交换界转成跨步代价的上界。
