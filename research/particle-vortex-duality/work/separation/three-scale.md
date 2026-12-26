# 一枚固定实窗的三个倍率

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b\le\beta_\chi$。取任一 $s>1$，$q=s^{-2}$，$h_s(x)=s^{-1}h(x/s)$。用[带同键项的无源真空读数](../current/start.md)，记
$$
       V_R(h)=\mathbb E_0 I_R(h)^2,\qquad
       A_R(h)=s^2 V_R(h_{s^2})-(1+q)s V_R(h_s)+q V_R(h).
$$
相位用格键上的线积分或边中点值。$A_R$ 消去物理动量的任意齐次二次和四次接触项，不用它们各向同性。用[三频记号](sextic.md)的 $D_3(R)$，有
$$
  \boxed{\begin{aligned}
        |A_R(h)|&\le C_h R D_3(R)+C_h/R,\\
        A_R(h)&\ge c_h R D_3(R)-C_h/R .
      \end{aligned}}                                                       \tag{1}
$$
第一行允许任意固定实紧支光滑一形式。第二行允许**任意一枚**实紧支光滑有旋窗，各常数可依赖 $s$，与温度及尺度无关。因而这一枚窗的上侧有界就给[离点 Yukawa 表示](third.md)，在正质量列也给真实单流阈值和[一荷角片的 Schatten 估计](schatten.md)。由[无序侧下界 (3)](sextic.md#无序侧的各阶下界)，在 $R m_{\rm ax}(b)$ 落于正紧段时，这个三倍率差本身有正下界。不需要假设质量均有限留在连续极限中。

## 乘子

以下 $\widehat K$ 为键中点约定的原格真空流乘子。令
$$
      L_R(p)=R\left[
           q^{-2}\widehat K(q p/R)
           -(1+q) q^{-1}\widehat K(\sqrt q\,p/R)
                            +q\widehat K(p/R)\right].
$$
按[线积分的 Parseval 换算](../current/subtraction.md#轴向读数确定全部极限)，
$$
               A_R(h)
                =\int\widehat h(p)^* L_R(p)\widehat h(p)
                                  \frac{d^3p}{(2\pi)^3}+O_h(R^{-1}).
$$
确实每一项从线积分换到中点时只改变各固定 Schwartz 半范数 $O_h(R^{-2})$，原格乘子模至多常数，余下 Fourier 原像可取任意逆幂。每缩放一次窗，积分换元付 $s$，还有定义内的 $s$，故乘子系数为 $q^{-1}$。在[六次加权式 (2)](sixth.md#频率侧)中二、四次项全消，得到
$$
         |L_R(p)|\le C_s R d_3(R)(1+|p|^6),
            \qquad \sup_{1/2<|p|<2}|\nabla L_R(p)|\le C_s R d_3(R).
                                                                            \tag{2}
$$
这就给 (1) 首式。

## 从一根轴读出下界

取原格坐标 $0,1,2$，令 $p=e_1$，读第零分量。置 $M^2=\lambda/x_R$，将 $x(u/R)/x_R$ 换为 $u^2$，$u=1,\sqrt q,q$。相对误差 $O_s(R^{-2})$，因 $k_b$ 一致有界，乘 $R$ 后只损失 $O_s(R^{-1})$。故
$$
 \begin{aligned}
     e_0^{\mathsf T} L_R(e_1)e_0
        &= R \int
                   \left(\frac1{q^2+M^2}
                     -\frac{1+q}{q+M^2}
                              +\frac{q}{1+M^2}\right)d\sigma_b(\lambda)
                     +O_s(R^{-1})\\
        &= R \int
             \frac{q(1-q)(1-q^2)}
                          {(q^2+M^2)(q+M^2)(1+M^2)}
                    \,d\sigma_b(\lambda)+O_s(R^{-1})\\
        &\ge c_s R D_3(R)-C_s/R .
 \end{aligned}
$$
同样，对 $p=u e_1$，将分子再乘 $u^6$，三个分母中的常数 $q^2,q,1$ 各乘 $u^2$。在任意固定正紧段误差仍为 $O(R^{-1})$。若只需一枚特选窗，可直接用 (2) 和这条轴。任取非零实紧支光滑标量 $\phi$，用 $h(x)=C_L\phi(x/L)\cos(x_1)e_0$ 归一到二阶范数一。其 Fourier 模平方测度集中于 $\pm e_1$，任意固定多项式权下都成立。故积分与轴值之差至多 $\epsilon_L R d_3(R)$，$\epsilon_L\to0$。取固定大 $L$ 得 (1)。

## 任意有旋窗的极限

取 $R D_3(R)\le C\Lambda_R$，$R\Lambda_R\to\infty$。沿[紧化质量测度](third.md)满足 $\eta_R/\Lambda_R\Rightarrow\eta$ 的列，置 $b_\infty=\eta(\{\infty\})$，$d\rho=(1+M^2)^3d\eta$ 于有限处。则
$$
 \begin{aligned}
 \lim_R \frac{A_R(h)}{\Lambda_R}
     &=q(1-q)(1-q^2)\int
           |p|^6 |\Pi(p)\widehat h(p)|^2\\
     &\qquad\qquad\cdot
       \left[b_\infty+\int_{[0,\infty)}
            \frac{d\rho(M)}
             {(q^2|p|^2+M^2)(q|p|^2+M^2)(|p|^2+M^2)}\right]
                                     \frac{d^3p}{(2\pi)^3}.
 \end{aligned}                                                             \tag{3}
$$
这里 $\Pi(p)=I-pp^{\mathsf T}/|p|^2$。证明旋转时允许在 (2) 取任一向量分量的交叉配对。令 $\psi(x)$ 为两测试的实空间互相关矩阵，按中心反演取偶。三项合成测试
$$
          B(x)=q^{-2}\psi(qx)-(1+q)q^{-1}\psi(\sqrt q x)+q\psi(x)
$$
在零处的二、四阶全消。将测试减去正交旋转平均，所得差的零阶只剩无迹矩阵，乘径向紧支截断时其与原格完整 $K$ 的和由立方对称逐格距恰为零。取截断在零附近为一，减掉这项。余下旋转差测试在零处至少六阶消失，仍有零正交平均。由[六次集中项的角平均 (1)](homogeneous.md)即得到零极限。因此按 (2) 在离零紧集取 $L_R/\Lambda_R$ 的任意局部一致聚点，全部正交协变。它还横向，因为每一原格乘子都由格点动量消灭，各自乘 $R/\Lambda_R$ 后把重标动量换为 $p$ 只损失 $O_p(1/(R\Lambda_R))$。现在用上一节的轴向公式，在紧化质量轴上取连续极限即可。频率积分的尾由 (2) 控制。

若 $R^2 D_3(R)\to\infty$，取 $\Lambda_R=R D_3(R)$，则 $\eta$ 为概率测度。对每个有旋窗，(3) 右侧在所有此类测度中有共同正下界，只须在 $|\Pi(p)\widehat h(p)|$ 有正下界的一个离零小球上积分。故有 $c_h>0$，使在 $R^2 D_3(R)$ 充分大时 $A_R(h)\ge c_h R D_3(R)$。其余情况由 (1) 第一行放大加性常数即得第二行。
