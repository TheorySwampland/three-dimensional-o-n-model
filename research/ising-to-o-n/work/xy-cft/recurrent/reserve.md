# 高斯层收缩的三个严格指数

**研究推导，待复核。** 三维临界自由 XY 及[双内边](trace.md)的磁单位。强化普通过去界为
$$
   D=D_R\to0,\qquad X_s/X_R\lesssim(s/R)^{29/20}\quad(1\le s\le R),
      \qquad \rho=31/20 .
$$
以下暂记 $G=G_R$ 为当前协方差，所有位置落在同一固定紧盒，核乘法、迹和配对均用格点体积元。$W$ 是 $G$ 的实配对和，$M(I)=\mathbb E X_I$，$\Delta=W-M$。对表 $U$ 记 $U_{ij}(I)=U(I\sqcup\{i,j\})$，
$$
  \Phi_U(h)=\sum_{n\ge0}\frac1{n!}\int U(i_1,\ldots,i_n)\,
                                           \prod h(i_j)di_j .
$$
取非负对称半正定核
$$
            k=t^2 w G w+k_0,\qquad 0\le k_0(i,j)\lesssim1,
     \qquad k_0\succeq0,\qquad\|G^{1/2}k G^{1/2}\|\le c_0<1,
$$
$w$ 非负有界，$|t|$ 有界。取 $\gamma$ 为协方差 $k$ 的实高斯，$Z_k=\mathbb E_\gamma\Phi_W(\gamma)=\det(1-Gk)^{-1/2}$。

## 结论

置
$$
      U_{ij}=\Delta_{ij}-G_{ij}\Delta\ge0 .
$$
逐项非负来自[同色跨组配对](../../os/cluster.md#结论)，并有 $U_{ij}\le W_{ij}-G_{ij}W$，由 Ginibre。固定
$$
           a=17/50>1/3,\qquad b=18/25>2/3 .
$$
有
$$
 \boxed{\begin{aligned}
 \mathbb E_\gamma \Phi_\Delta(\gamma)/Z_k &\lesssim D^a,\\
 \iint \mathbb E_\gamma\Phi_{U_{ij}}(\gamma)\,di\,dj/Z_k
                                   &\lesssim D^a,\\
 \iint \mathbb E_\gamma\Phi_{(R_i)_j}(\gamma)\,di\,dj/Z_k
                                   &\lesssim D^b ,
 \end{aligned}}                                                       \tag{1}
$$
这里
$$
       R_i(I)=\Delta_i(I)-\sum_{v\in I} G_{iv}\Delta(I\setminus v)
           =\sum_{v\in I}L_{iv}(I\setminus v)\ge0 ,
 \qquad L_{iv}(A)=\mathbb E[(G_{iv}-Y_iY_v)X_A].
$$
末式在零场一次整体旋转 $Y_i X_I$ 得到。特别是 $R_i$ 为逐标号非负表。若 $f,g$ 是非负密度有界的宽窗，还有
$$
 \iint\mathbb E_\gamma\Phi_{(U_{ij})_{fg}}(\gamma)\,di\,dj/Z_k
       +\int\mathbb E_\gamma\Phi_{\Delta_{ig}}(\gamma)\,di/Z_k
                        \lesssim D^a .                               \tag{2}
$$

## 单层估计的指数

按 $\exp(u X k X/2)$ 增权，$0\le u\le1$，协方差记 $S_u$，高斯对照记 $\widehat S_u=G(1-u k G)^{-1}$。以下用到[高斯辅助层](hybrid.md)和[双内边](trace.md)的证明，列出对核及指数的调整。

首先 $\operatorname{Tr}(G^{1/2} k G^{1/2})^2\lesssim1$，由[四次迹](matching.md#高斯图中未一致的费用)、有界核的二次迹及 Cauchy。这给出
$$
 e^{u\operatorname{Tr}(kG)/2}
        \le \mathbb E e^{u X k X/2}\le Z_{uk}
                     \lesssim e^{u\operatorname{Tr}(kG)/2}.
$$
左边用 Jensen，右边用 Wick 和行列式。故[局部探针与六阶控制](hybrid.md#相对传播)中所需的配分比有界。$\widehat S_u-G$ 仍逐点有界，首项 $GkG$ 用三重卷积，余项按 $G^{1/2}k G^{1/2}$ 的幂及一致算子余隙求和，利用半正定核的对角控制全部值。故四阶宽窗上界 $O(D)$ 和六阶末两腿估计均不变。

在[两条内边](trace.md#两条内边)中，$k_0$ 与最大一档并用。它有一致有界的乘积窗分解费用。事实上适当除以常数后，$k_0(i,j)$ 是长度至多一的实向量的内积。分两份向量，用互相正交的附加方向各自补至单位。用同一标准高斯作投影，两个投影符号的乘积期望等于 $2\arcsin(k_0(i,j))/\pi$，由平面均匀角得出。再展开 $\sin(\pi x/2)$，绝对系数和有限，各次幂用独立符号，给出所需分解。

取该文的 $\theta=27/50$。两内边六阶误差各指数为
$$
  \theta(6-3\rho),\quad 1+\theta(3-2\rho),\quad
                  5/4+\theta(3-5\rho/2),
$$
分别为 $0.729,0.946,0.7775$，都超过 $b$。单内边起点按 $r$ 档同时有两个界
$$
            C\min\{D r^{-\rho},D^{2/3}r^{3-5\rho/3}\}.
$$
第一项由[负四阶的非负性](../../os/cluster.md#分量不等式)及大窗上界，第二项同[单内边起点](trace.md#一条内边)。以 $r=D^{1/(9-2\rho)}$ 分开求和所得指数为 $(9-3\rho)/(9-2\rho)>b$。因此该文两次积分比较给
$$
 \left|\iint k(i,j)\kappa_u(X_i,X_j,F,H)di\,dj\right|
                + |(\widehat S_u-S_u)(f,h)|\lesssim D^b              \tag{3}
$$
对任意模一致有界的宽窗 $F=X_f,H=X_h$。这里特别使用第一色的负四阶累积量逐项非负，在增权后由[易轴的两组配对](easy.md#有限图界)保证。

## 无外腿的收缩

写 $K_u=-\kappa_{4,u}$，只用第一色。先证
$$
              \int k(i,j)k(l,m) K_u(i,j,l,m)
                      \,di\,dj\,dl\,dm\lesssim D^a .                \tag{4}
$$
同[内边的分档](trace.md#两条内边)，取两档半径 $r\le s$。$K_u$ 至多为两种跨对的 $S_u$ 配对和，因原两对乘积的协方差非负。$S_u\lesssim1+G$，故该档用四圈给
$$
                   C r^{9/4-\rho}s^{9/4-\rho}.
$$
对 $s\le D^{49/200}$ 求和付 $O(D^{0.343})$。对 $s>D^{49/200}$，先将另一档放回整个 $k$，再用 (3) 及 $s^{-\rho}$ 包络，费用至多 $C D^{b-(49/200)\rho}=C D^{0.34025}$。均已足够。

置 $E_u=\widehat S_u-S_u$，精确地
$$
        E'_u=E_u k\widehat S_u+S_u k E_u+\tfrac12 K_u:k ,
                \qquad (K_u:k)_{ij}=\iint K_u(i,j,l,m)k(l,m)\,dl\,dm.
$$
$E_0=0$，各传播核及末项非负，故 $E_u$ 逐点非负。将此式同 $k$ 配对。两项中 $k\widehat S_u k$ 及 $k S_u k$ 均逐点有界，因 $k G k$ 用三重卷积、高斯增量逐点有界。故前两项付 $O(D^b)$，末项用 (4)。有 $\operatorname{Tr}(k E_u)\lesssim D^a$。积分即给
$$
       0\le \log Z_k-\log\mathbb E e^{X k X/2}\lesssim D^a ,
$$
即 (1) 首行。由 (3)、宽窗四阶 $O(D)$ 和高斯配方，若给 $\Delta$ 添至多四枚固定非负宽窗，同一上界仍然成立。这给出 (1) 第二行及 (2)，因为可直接放大到 $\Delta$ 添宽窗。

## 一枚减去高斯配对的腿

高斯分部积分给
$$
  \mathbb E_\gamma \Phi_{(R_i)_j}(\gamma)
   =\mathbb E_\gamma[
       \Phi_{\Delta_{ij}}(\gamma)-G_{ij}\Phi_\Delta(\gamma)
                    -(G\gamma)_i\Phi_{\Delta_j}(\gamma)] .
$$
对 $W$ 三项抵消，对 $M$ 用高斯分部。记 $Z_M=\mathbb E e^{XkX/2}$，遂有
$$
       \mathbb E_\gamma\Phi_{(R_i)_j}(\gamma)
            = Z_M\,[G-S_1+G k S_1]_{ij}
            = Z_M\,[(1-G k)E_1]_{ij}.
$$
左端逐项非负，右端按 $E_1$ 放大后在宽窗上至多 $C D^b Z_k$。这就得到 (1) 最后一行。
